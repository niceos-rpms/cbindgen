Name:           cbindgen
Version:        0.29.0
Release:        1%{?dist}
Summary:        Generate C/C++ headers from Rust definitions
Summary(ru):    Генерация C/C++ заголовков из Rust

License:        MPL-2.0
URL:            https://github.com/eqrion/cbindgen
Source0:        https://github.com/mozilla/cbindgen/archive/v%{version}/%{name}-%{version}.tar.gz

Packager:       NICE SOFT GROUP LLC (ООО "НАЙС СОФТ ГРУПП") 5024245440 <niceos@ncsgp.ru>
Vendor:         NiceSOFT
Distribution:   NiceOS.Core
BugURL:         https://bugs.niceos.ru/
VCS:            https://specs.niceos.ru/rmps/%{name}

BuildRequires:  cargo
BuildRequires:  rust

Provides:       bundled(cbindgen) = %{version}-%{release}

%description
cbindgen is a tool that generates C/C++ header files from Rust source code. It helps maintain stable C APIs for Rust libraries and simplifies interoperability with C/C++ projects.

%description -l ru
cbindgen — утилита для генерации C/C++ заголовочных файлов из исходников Rust. Она упрощает создание и поддержку C API для библиотек на Rust и облегчает взаимодействие с проектами на C/C++.

%prep
%autosetup -n %{name}-%{version}

%build
cargo build --release --locked

%install
%{__install} -D -p -m 0755 target/release/%{name} %{buildroot}%{_bindir}/%{name}

%files
%license LICENSE
%doc README.md
%{_bindir}/%{name}

%changelog
* Tue Jan 13 2026 NiceOS Team <niceos@ncsgp.ru> - 0.29.0-1
- Initial build for NiceOS (Первая сборка для НАЙС.ОС)
