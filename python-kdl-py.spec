# Copyright 2026 Wong Hoi Sing Edison <hswong3i@pantarei-design.com>
#
# Licensed under the Apache License, Version 2.0 (the "License");
# you may not use this file except in compliance with the License.
# You may obtain a copy of the License at
#
#     http://www.apache.org/licenses/LICENSE-2.0
#
# Unless required by applicable law or agreed to in writing, software
# distributed under the License is distributed on an "AS IS" BASIS,
# WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
# See the License for the specific language governing permissions and
# limitations under the License.

%global debug_package %{nil}

%global source_date_epoch_from_changelog 0

Name: python-kdl-py
Epoch: 100
Version: 1.5.1
Release: 1%{?dist}
BuildArch: noarch
Summary: A parser for the KDL language
License: MIT
URL: https://github.com/tabatkins/kdlpy/tags
Source0: %{name}_%{version}.orig.tar.gz
BuildRequires: fdupes
BuildRequires: python-rpm-macros
BuildRequires: python3-devel
BuildRequires: python3-pip

%description
A handwritten Python 3.12+ implementation of a parser for the KDL
Document Language, fully compliant with KDL 2.0.0, with automatic
fallback support for parsing legacy KDL 1.0.0 documents (see
ParseConfig.version). Printing always produces valid KDL 2.0.0.

%prep
%autosetup -T -c -n %{name}_%{version}-%{release}
tar -zx -f %{S:0} --strip-components=1 -C .

%build
pip wheel \
    --no-deps \
    --no-build-isolation \
    --wheel-dir=dist \
    .

%install
pip install \
    --no-deps \
    --ignore-installed \
    --root=%{buildroot} \
    --prefix=%{_prefix} \
    dist/*.whl
find %{buildroot}%{python3_sitelib} -type f -name '*.pyc' -exec rm -rf {} \;
fdupes -qnrps %{buildroot}%{python3_sitelib}

%check

%if 0%{?suse_version} >= 1500
%package -n python%{python3_version_nodots}-kdl-py
Summary: A parser for the KDL language
Requires: python3
Provides: python3-kdl-py = %{epoch}:%{version}-%{release}
Provides: python3dist(kdl-py) = %{epoch}:%{version}-%{release}
Provides: python%{python3_version}-kdl-py = %{epoch}:%{version}-%{release}
Provides: python%{python3_version}dist(kdl-py) = %{epoch}:%{version}-%{release}
Provides: python%{python3_version_nodots}-kdl-py = %{epoch}:%{version}-%{release}
Provides: python%{python3_version_nodots}dist(kdl-py) = %{epoch}:%{version}-%{release}

%description -n python%{python3_version_nodots}-kdl-py
A handwritten Python 3.12+ implementation of a parser for the KDL
Document Language, fully compliant with KDL 2.0.0, with automatic
fallback support for parsing legacy KDL 1.0.0 documents (see
ParseConfig.version). Printing always produces valid KDL 2.0.0.

%files -n python%{python3_version_nodots}-kdl-py
%license LICENSE
%{_bindir}/*
%{python3_sitelib}/*
%endif

%if !(0%{?suse_version} >= 1500)
%package -n python3-kdl-py
Summary: A parser for the KDL language
Requires: python3
Provides: python3-kdl-py = %{epoch}:%{version}-%{release}
Provides: python3dist(kdl-py) = %{epoch}:%{version}-%{release}
Provides: python%{python3_version}-kdl-py = %{epoch}:%{version}-%{release}
Provides: python%{python3_version}dist(kdl-py) = %{epoch}:%{version}-%{release}
Provides: python%{python3_version_nodots}-kdl-py = %{epoch}:%{version}-%{release}
Provides: python%{python3_version_nodots}dist(kdl-py) = %{epoch}:%{version}-%{release}

%description -n python3-kdl-py
A handwritten Python 3.12+ implementation of a parser for the KDL
Document Language, fully compliant with KDL 2.0.0, with automatic
fallback support for parsing legacy KDL 1.0.0 documents (see
ParseConfig.version). Printing always produces valid KDL 2.0.0.

%files -n python3-kdl-py
%license LICENSE
%{_bindir}/*
%{python3_sitelib}/*
%endif

%changelog
