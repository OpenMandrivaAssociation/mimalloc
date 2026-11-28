%define major 2
%define libname %mklibname mimalloc-secure %{major}
%define devname %mklibname -d mimalloc-secure
%define _empty_manifest_terminate_build 0

Name:		mimalloc
Version:	2.2.7
Release:	1
Summary:	Compact general purpose allocator
Group:		System/Libraries
License:	MIT
URL:		https://github.com/microsoft/mimalloc
Source0:	https://github.com/microsoft/mimalloc/archive/refs/tags/v%{version}/%{name}-%{version}.tar.gz

# Ladybird links this as its heap and must not replace malloc in every
# process that loads the library. The secure build is what Ladybird's
# vcpkg port selects. Release builds there also turn padding off, so
# allocations stay in the size class the secure checks would otherwise
# bump. The shared library is therefore libmimalloc-secure, not
# libmimalloc.
BuildRequires:	cmake
BuildSystem:	cmake
BuildOption:	-DMI_SECURE=ON
BuildOption:	-DMI_OVERRIDE=OFF
BuildOption:	-DMI_NO_PADDING=ON
BuildOption:	-DMI_USE_CXX=ON
BuildOption:	-DMI_BUILD_SHARED=ON
BuildOption:	-DMI_BUILD_STATIC=OFF
BuildOption:	-DMI_BUILD_OBJECT=OFF
BuildOption:	-DMI_BUILD_TESTS=OFF
BuildOption:	-DMI_INSTALL_TOPLEVEL=ON

%description
mimalloc is a general purpose allocator with a small footprint.

This build is the secure variant Ladybird links. It does not override
the system malloc.

%package -n %{libname}
Summary:	Secure mimalloc shared library
Group:		System/Libraries

%description -n %{libname}
Secure mimalloc shared library. Allocations go through mi_malloc and
the other mi_* entry points. The system allocator is left alone.

%package -n %{devname}
Summary:	Development files for mimalloc
Group:		Development/C
Requires:	%{libname} = %{EVRD}
Provides:	%{name}-devel = %{EVRD}

%description -n %{devname}
Headers, pkg-config file and CMake package for the secure mimalloc
library. The imported target is mimalloc.

%files -n %{libname}
%license LICENSE
%{_libdir}/libmimalloc-secure.so.%{major}*

%files -n %{devname}
%{_includedir}/mimalloc.h
%{_includedir}/mimalloc-override.h
%{_includedir}/mimalloc-new-delete.h
%{_includedir}/mimalloc-stats.h
%{_libdir}/libmimalloc-secure.so
%{_libdir}/cmake/mimalloc/
%{_libdir}/pkgconfig/mimalloc.pc
