Name:           lm-sensors
Version:        3.6.0
Release:        1%{?dist}
Summary:        Hardware monitoring tools for temperatures, voltages, and fan speeds
Summary(ru):    Инструменты для мониторинга температур, напряжений и скоростей вентиляторов
License:        GPL-2.0-only
URL:            https://github.com/lm-sensors/lm-sensors/releases
Source0:        https://github.com/lm-sensors/lm-sensors/archive/V3-6-0/lm-sensors-3-6-0.tar.gz

Packager:       NICE SOFT GROUP LLC (ООО "НАЙС СОФТ ГРУПП") 5024245440 <niceos@ncsgp.ru>
Vendor:         NiceSOFT
Distribution:   NiceOS.Core
BugURL:         https://bugs.niceos.ru/
VCS:            https://specs.niceos.ru/rmps/%{name}

BuildRequires:  bison
BuildRequires:  flex
BuildRequires:  gcc
BuildRequires:  glibc-devel
BuildRequires:  libgcc-devel
BuildRequires:  make
BuildRequires:  which

Requires:       linux >= 4.19.52-2
Requires:       perl

Provides:       lm_sensors

%description
lm-sensors is a collection of tools and libraries for monitoring hardware sensors on
Linux systems. It allows you to detect sensors and read values such as temperatures,
voltages, and fan speeds, helping prevent overheating and other hardware issues.

The package includes support for many sensor chips as well as utilities for
configuration and for displaying collected information. It is useful for system
administrators, hardware specialists, and end users who want to keep their systems in
good health.

%description -l ru
lm-sensors — это набор утилит и библиотек для мониторинга аппаратных датчиков в Linux.
Он позволяет обнаруживать датчики и считывать значения температуры, напряжений и
скоростей вентиляторов, помогая предотвращать перегрев и другие проблемы с железом.

Пакет включает поддержку множества чипов датчиков, а также инструменты для настройки и
отображения собранной информации. Полезен системным администраторам, специалистам по
аппаратному обеспечению и обычным пользователям, которые хотят контролировать
состояние системы.

%package        devel
Summary:        Development files for lm-sensors
Summary(ru):    Файлы для разработки приложений с использованием lm-sensors
Requires:       %{name} = %{version}-%{release}
Provides:       lm_sensors-devel = %{version}-%{release}

%description -n %{name}-devel
The %{name}-devel package contains header files and linker symlinks needed to build
applications that use libsensors for hardware monitoring.

%description -l ru -n %{name}-devel
Пакет %{name}-devel содержит заголовочные файлы и ссылки для линковки, необходимые для
разработки приложений, использующих libsensors для мониторинга аппаратных датчиков.

%package        doc
Summary:        Documentation for lm-sensors
Summary(ru):    Документация для lm-sensors
Requires:       %{name} = %{version}-%{release}
BuildArch:      noarch

%description -n %{name}-doc
Documentation for using and developing with lm-sensors.

%description -l ru -n %{name}-doc
Документация по использованию и разработке с lm-sensors.

%prep
%setup -qn %{name}-3-6-0

%build
make all %{?_smp_mflags}

%install
rm -rf %{buildroot}
mkdir -p %{buildroot}/usr/lib
mkdir -p %{buildroot}/usr/share
make PREFIX=%{buildroot}/usr \
     BUILD_STATIC_LIB=0 \
     MANDIR=%{buildroot}/usr/share/man install

install -v -m 0755 -d %{buildroot}/usr/share/doc/%{name}-%{version}
cp -rv README INSTALL doc/* %{buildroot}/usr/share/doc/%{name}-%{version}

%check

%post
/sbin/modprobe i2c-dev || true
/sbin/ldconfig

%postun
/sbin/modprobe -r i2c-dev || true
/sbin/ldconfig

%files
%{_bindir}/*
%{_sbindir}/*
%{_libdir}/libsensors.so.5
%{_libdir}/libsensors.so.5.0.0

%files devel
%{_includedir}/*
%{_libdir}/libsensors.so

%files doc
%{_docdir}/*
%{_mandir}/*

%changelog
* Mon Jan 12 2026 NiceOS Team <niceos@ncsgp.ru> - 3.6.0-1
- Initial build for NiceOS (Первая сборка для НАЙС.ОС)
