# RU: Опционально собирать DAFSA-представление списка.
# EN: Optionally build a DAFSA representation of the list.
%bcond_with dafsa

Name:           publicsuffix-list
Version:        20250116
Release:        1%{?dist}

Summary:        Cross-vendor public domain suffix database
Summary(ru):    Межвендорный список публичных доменных суффиксов
License:        MPL-2.0
URL:            https://publicsuffix.org/
Source0:        https://publicsuffix.org/list/public_suffix_list.dat
Source1:        https://www.mozilla.org/media/MPL/2.0/index.txt
Source2:        https://github.com/publicsuffix/list/raw/main/tests/test_psl.txt

Packager:       NICE SOFT GROUP LLC (ООО "НАЙС СОФТ ГРУПП") 5024245440 <niceos@ncsgp.ru>
Vendor:         NiceSOFT
Distribution:   NiceOS.Core
BugURL:         https://bugs.niceos.ru/
VCS:            https://specs.niceos.ru/rmps/%{name}

BuildArch:      noarch

%if %{with dafsa}
BuildRequires:  psl-make-dafsa
%endif

%description
The Public Suffix List is a cross-vendor initiative to provide an accurate list
of domain name suffixes, maintained by Mozilla volunteers and by submissions
from registries. Software using the Public Suffix List can determine where
cookies may and may not be set, protecting users from being tracked across
sites.

%description -l ru
Public Suffix List — межвендорная инициатива, предоставляющая точный список
доменных суффиксов, поддерживаемый силами волонтёров Mozilla и регистраторами.
ПО, использующее Public Suffix List, может определять, где cookies могут и не
могут быть установлены, защищая пользователей от межсайтового отслеживания.

%if %{with dafsa}
%package        dafsa
Summary:        Cross-vendor public domain suffix database in DAFSA form
Summary(ru):    Межвендорный список публичных суффиксов в формате DAFSA

%description -n %{name}-dafsa
This package includes a DAFSA representation of the Public Suffix List for
runtime loading.

%description -l ru -n %{name}-dafsa
Пакет содержит представление Public Suffix List в формате DAFSA для загрузки во
время выполнения.
%endif

%prep
%setup -c -T
cp -av %{SOURCE0} .
install -m 0644 -p -v %{SOURCE1} COPYING

%build
%if %{with dafsa}
LC_CTYPE=C.UTF-8 \
psl-make-dafsa --output-format=binary \
    public_suffix_list.dat public_suffix_list.dafsa
%endif

%install
install -m 0644 -p -D %{SOURCE0} %{buildroot}%{_datadir}/publicsuffix/public_suffix_list.dat
install -m 0644 -p -D %{SOURCE2} %{buildroot}%{_datadir}/publicsuffix/test_psl.txt
ln -sf public_suffix_list.dat %{buildroot}%{_datadir}/publicsuffix/effective_tld_names.dat

%if %{with dafsa}
install -m 0644 -p -D public_suffix_list.dafsa %{buildroot}%{_datadir}/publicsuffix/public_suffix_list.dafsa
%endif

%files
%license COPYING
%dir %{_datadir}/publicsuffix
%{_datadir}/publicsuffix/effective_tld_names.dat
%{_datadir}/publicsuffix/public_suffix_list.dat
%{_datadir}/publicsuffix/test_psl.txt

%if %{with dafsa}
%files dafsa
%license COPYING
%dir %{_datadir}/publicsuffix
%{_datadir}/publicsuffix/public_suffix_list.dafsa
%endif

%changelog
* Mon Jan 19 2026 NiceOS Team <niceos@ncsgp.ru> - 20250116-1
- Initial build for NiceOS (Первая сборка для НАЙС.ОС)
