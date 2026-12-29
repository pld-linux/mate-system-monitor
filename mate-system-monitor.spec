#
# Conditional build:
%bcond_with	wnck	# wnck support

Summary:	Process and resource monitor for MATE desktop
Summary(pl.UTF-8):	Monitor procesów w zasobów dla środowiska MATE
Name:		mate-system-monitor
Version:	1.28.2
Release:	2
License:	GPL v2+
Group:		X11/Applications
#Source0Download: https://github.com/mate-desktop/mate-system-monitor/releases
#Source0:	https://github.com/mate-desktop/mate-system-monitor/releases/download/v%{version}/%{name}-%{version}.tar.xz
# v1.28.1 tarball attached to v1.28.2 tag
Source0:	https://github.com/mate-desktop/mate-system-monitor/archive/v%{version}/%{name}-%{version}.tar.gz
# Source0-md5:	5046e417573229cf7623163e0828e341
URL:		https://wiki.mate-desktop.org/mate-desktop/applications/mate-system-monitor/
BuildRequires:	autoconf >= 2.63
BuildRequires:	automake >= 1:1.11
BuildRequires:	dbus-glib-devel >= 0.70
BuildRequires:	desktop-file-utils
BuildRequires:	docbook-dtd412-xml
BuildRequires:	gettext-tools >= 0.19.8
BuildRequires:	glib2-devel >= 1:2.68.0
BuildRequires:	glibmm-devel >= 2.26.0
BuildRequires:	gtk+3-devel >= 3.22.0
BuildRequires:	gtkmm3-devel >= 3.8.1
BuildRequires:	libgtop-devel >= 1:2.37.2
BuildRequires:	librsvg-devel >= 2.35
BuildRequires:	libstdc++-devel >= 6:4.7
BuildRequires:	libtool >= 2:2.2
%{?with_wnck:BuildRequires:	libwnck-devel >= 3.0.0}
BuildRequires:	libxml2-devel >= 2.0
BuildRequires:	mate-common
BuildRequires:	pkgconfig >= 1:0.19
BuildRequires:	polkit-devel
BuildRequires:	rpmbuild(find_lang) >= 1.36
BuildRequires:	rpmbuild(macros) >= 1.592
BuildRequires:	startup-notification-devel
BuildRequires:	systemd-devel >= 44
BuildRequires:	tar >= 1:1.22
BuildRequires:	xz
BuildRequires:	yelp-tools
Requires(post,postun):	desktop-file-utils
Requires:	glib2%{?_isa} >= 1:2.68.0
Requires:	glibmm%{?_isa} >= 2.26.0
Requires:	gtk+3%{?_isa} >= 3.22.0
Requires:	gtkmm3%{?_isa} >= 3.8.1
Requires:	libgtop%{?_isa} >= 1:2.37.2
Requires:	librsvg%{?_isa} >= 2.35
%{?with_wnck:Requires:	libwnck%{?_isa} >= 3.0.0}
Requires:	mate-desktop
BuildRoot:	%{tmpdir}/%{name}-%{version}-root-%(id -u -n)

%description
mate-system-monitor allows to graphically view and manipulate the
running processes on your system. It also provides an overview of
available resources such as CPU and memory.

%description -l pl.UTF-8
mate-system-monitor pozwala na graficzny podgląd i operowanie na
procesach działających w systemie. Zapewnia także widok dostępnych
zasobów, takich jak procesor i pamięć.

%prep
%setup -q

%{__sed} -i -e '/po\/Makefile\.in/d' configure.ac

%build
%{__gettextize}
%{__libtoolize}
%{__aclocal} -I m4
%{__autoconf}
%{__autoheader}
%{__automake}
%configure \
	--disable-silent-rules \
	--disable-static \
	--enable-compile-warnings=minimum \
	%{?with_wnck:--enable-wnck}

%{__make}

%install
rm -rf $RPM_BUILD_ROOT

%{__make} install \
	DESTDIR=$RPM_BUILD_ROOT

# not supported by glibc (as of 2.24-1)
%{__rm} -r $RPM_BUILD_ROOT%{_localedir}/{frp,ie,jv,ku_IQ,nah,pms,tzm}
%{__rm} -r $RPM_BUILD_ROOT%{_datadir}/help/{frp,ie,ku_IQ,nah}

desktop-file-install \
	--delete-original \
	--remove-category=MATE \
	--add-category=X-Mate \
	--dir $RPM_BUILD_ROOT%{_desktopdir} \
	$RPM_BUILD_ROOT%{_desktopdir}/%{name}.desktop

%find_lang %{name} --with-mate

%clean
rm -rf $RPM_BUILD_ROOT

%post
%glib_compile_schemas
%update_desktop_database_post

%postun
%glib_compile_schemas
%update_desktop_database_postun

%files -f %{name}.lang
%defattr(644,root,root,755)
%doc AUTHORS ChangeLog NEWS README TODO
%attr(755,root,root) %{_bindir}/mate-system-monitor
%dir %{_libexecdir}/%{name}
%attr(755,root,root) %{_libexecdir}/%{name}/msm-kill
%attr(755,root,root) %{_libexecdir}/%{name}/msm-renice
%{_datadir}/metainfo/mate-system-monitor.appdata.xml
%{_datadir}/glib-2.0/schemas/org.mate.system-monitor.*.xml
%{_datadir}/polkit-1/actions/org.mate.mate-system-monitor.policy
%{_desktopdir}/mate-system-monitor.desktop
%{_pixmapsdir}/mate-system-monitor
%{_mandir}/man1/mate-system-monitor.1*
