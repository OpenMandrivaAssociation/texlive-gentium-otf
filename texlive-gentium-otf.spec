%global tl_name gentium-otf
%global tl_revision 77682

Name:		texlive-%{tl_name}
Epoch:		1
Version:	1.01
Release:	%{tl_revision}.1
Summary:	Support Gentium fonts for LuaLaTeX and XeLaTeX
Group:		Publishing
URL:		https://www.ctan.org/tex-archive/fonts/gentium-otf
License:	lppl1.3
Source0:	https://mirrors.ctan.org/systems/texlive/tlnet/archive/gentium-otf.r%{tl_revision}.tar.xz
Source1:	https://mirrors.ctan.org/systems/texlive/tlnet/archive/gentium-otf.doc.r%{tl_revision}.tar.xz
BuildArch:	noarch
BuildSystem:	texlive
Provides:	texlive(%{tl_name}) = %{tl_revision}

%description
This package supports the free TrueType Gentium fonts from the gentium-
sil package and defines missing typefaces. All font features are
available via special macros. The package works only for
LuaLaTeX/XeLaTeX.

