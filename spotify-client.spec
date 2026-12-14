%global         debug_package %{nil}
%global         __strip /bin/true
# Build id links are sometimes in conflict with other RPMs.
%define         _build_id_links none

# Remove bundled libraries from requirements/provides
%global         __requires_exclude ^(libcef\\.so.*|libwidevinecdm.*\\.so.*|libEGL\\.so.*|libGLESv2\\.so.*)$
%global         __provides_exclude ^(lib.*\\.so.*)$

Name:           spotify-client
Summary:        Spotify music player native client
Version:        1.3.12.2781.g1dd5c2566d12
Release:        1%{?dist}
Epoch:          1
License:        https://www.spotify.com/legal/end-user-agreement
URL:            http://www.spotify.com/
ExclusiveArch:  x86_64

Source0:        %{name}-%{version}.tar.xz
Source1:        spotify-update.py
Source2:        spotify-wrapper
Source3:        spotify.xml
Source4:        spotify.metainfo.xml

Source10:       README.Fedora

BuildRequires:  chrpath
BuildRequires:  desktop-file-utils
BuildRequires:  firewalld-filesystem
BuildRequires:  libappstream-glib

Provides:       spotify = %{version}-%{release}

Requires:       firewalld-filesystem
Requires(post): firewalld-filesystem
Requires:       hicolor-icon-theme
Requires:       libnotify%{?_isa}
Requires:       spotify-ffmpeg%{?_isa}

%description
Think of Spotify as your new music collection. Your library. Only this time your
collection is vast: millions of tracks and counting. Spotify comes in all shapes
and sizes, available for your PC, Mac, home audio system and mobile phone.
Wherever you go, your music follows you. And because the music plays live,
there’s no need to wait for downloads and no big dent in your hard drive.

%prep
%autosetup
cp %{SOURCE10} .
rm -fr apt-keys
chrpath -d libcef.so
chrpath -d spotify

%install
mkdir -p %{buildroot}%{_bindir}
mkdir -p %{buildroot}%{_datadir}/applications
mkdir -p %{buildroot}%{_datadir}/icons/hicolor
mkdir -p %{buildroot}%{_libdir}/%{name}

# Program resources
cp -frp * %{buildroot}%{_libdir}/%{name}

rm -fr %{buildroot}%{_libdir}/%{name}/{icons,spotify.desktop}

find %{buildroot}%{_libdir}/%{name} -name "*.so*" -exec chmod 755 {} \;
chmod 755 %{buildroot}%{_libdir}/%{name}/{spotify,spotify_gpu_probe}

# Desktop menu entry
install -p -m 644 spotify.desktop %{buildroot}%{_datadir}/applications/
sed -i -e 's/^Icon=.*/Icon=spotify/g' \
    %{buildroot}%{_datadir}/applications/spotify.desktop

# Wrapper script stuff
cat %{SOURCE2} | sed -e 's|INSTALL_DIR|%{_libdir}/%{name}|g' \
    > %{buildroot}%{_bindir}/spotify
chmod +x %{buildroot}%{_bindir}/spotify

# Icons
for size in 16 22 24 32 48 64 128 256 512; do
    install -p -D -m 644 icons/spotify-linux-${size}.png \
        %{buildroot}%{_datadir}/icons/hicolor/${size}x${size}/apps/spotify.png
done

# Firewalld rules
install -D -m 644 -p %{SOURCE3} \
    %{buildroot}%{_prefix}/lib/firewalld/services/spotify.xml

# Install AppData
mkdir -p %{buildroot}%{_metainfodir}/
install -p -m 0644 %{SOURCE4} %{buildroot}%{_metainfodir}/

%check
appstream-util validate-relax --nonet %{buildroot}%{_metainfodir}/spotify.metainfo.xml
desktop-file-validate %{buildroot}%{_datadir}/applications/spotify.desktop

%post
%firewalld_reload

%files
%doc README.Fedora
%{_bindir}/spotify
%{_datadir}/applications/spotify.desktop
%{_datadir}/icons/hicolor/*/apps/spotify.png
%{_libdir}/%{name}
%{_metainfodir}/spotify.metainfo.xml
%{_prefix}/lib/firewalld/services/spotify.xml

%changelog
* Mon Dec 14 2026 Simone Caronni <negativo17@gmail.com> - 1:1.3.12.2781.g1dd5c2566d12-1
- Update to 1.3.12.2781.g1dd5c2566d12.
- Trim changelog.

* Wed Nov 11 2026 Simone Caronni <negativo17@gmail.com> - 1:1.3.8.620.g39b276d5d7ac-1
- Update to 1.3.8.620.g39b276d5d7ac.

* Tue Oct 13 2026 Simone Caronni <negativo17@gmail.com> - 1:1.3.4.258.gc60b10b0946a-1
- Update to 1.3.4.258.gc60b10b0946a.

* Fri Oct 02 2026 Simone Caronni <negativo17@gmail.com> - 1:1.2.96.518.g366879e1-4
- Update AppStream metadata.

* Mon Sep 07 2026 Simone Caronni <negativo17@gmail.com> - 1:1.2.96.518.g366879e1-3
- Replace the bump script with spotify-update.py, which also finds the latest
  version.

* Sun Sep 06 2026 Simone Caronni <negativo17@gmail.com> - 1:1.2.96.518.g366879e1-2
- Update SPEC file, include crash handler config and assets.

* Thu Aug 20 2026 Simone Caronni <negativo17@gmail.com> - 1:1.2.96.518.g366879e1-1
- Update to 1.2.96.518.g366879e1.

* Sun Aug 09 2026 Simone Caronni <negativo17@gmail.com> - 1:1.2.95.453.g0eeebbed-1
- Update to 1.2.95.453.g0eeebbed.

* Mon Jun 15 2026 Simone Caronni <negativo17@gmail.com> - 1:1.2.92.147.g5b8f9367-1
- Update to 1.2.92.147.g5b8f9367.

* Mon May 25 2026 Simone Caronni <negativo17@gmail.com> - 1:1.2.90.451.gb094aab0-1
- Update to 1.2.90.451.gb094aab0.

* Tue May 19 2026 Simone Caronni <negativo17@gmail.com> - 1:1.2.89.539.gfb3c63a3-1
- Update to 1.2.89.539.gfb3c63a3.

* Tue Apr 07 2026 Simone Caronni <negativo17@gmail.com> - 1:1.2.86.502.g8cd7fb22-1
- Update to 1.2.86.502.g8cd7fb22.

* Sat Mar 14 2026 Simone Caronni <negativo17@gmail.com> - 1:1.2.84.476.ga1ff6607-1
- Update to 1.2.84.476.ga1ff6607.

* Tue Jan 13 2026 Simone Caronni <negativo17@gmail.com> - 1:1.2.79.427.g80eb4a07-1
- Update to 1.2.79.427.g80eb4a07.
