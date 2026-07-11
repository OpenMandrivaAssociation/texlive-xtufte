%global tl_name xtufte
%global tl_revision 76952

Name:		texlive-%{tl_name}
Epoch:		1
Version:	0.03
Release:	%{tl_revision}.1
Summary:	Extend the tufte document classes to run with unicode-aware engines
Group:		Publishing
URL:		https://www.ctan.org/tex-archive/macros/unicodetex/latex/xtufte
License:	lppl1.3
Source0:	https://mirrors.ctan.org/systems/texlive/tlnet/archive/xtufte.r%{tl_revision}.tar.xz
Source1:	https://mirrors.ctan.org/systems/texlive/tlnet/archive/xtufte.doc.r%{tl_revision}.tar.xz
BuildArch:	noarch
BuildSystem:	texlive
Provides:	texlive(%{tl_name}) = %{tl_revision}

%description
This package is a modified version of the CTAN package tufte-latex,
which is under the Apache2 License. The package allows you to use
LuaLaTeX (and hopefully also XeLaTeX) with OpenType and/or TrueType
fonts, and also by default Biber instead of BibTeX.

