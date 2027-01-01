---
title: "rpm-design(7)"
name: "rpm-design"
section: "7"
letter: "r"
url: "/docs/linux/man/7-rpm-design/"
description: "rpm-design – RPM design philosophy"
---

<p>rpm-design – RPM design philosophy</p> <h2>DESCRIPTION</h2>
<p>RPM is a general purpose software manager. It has two major parts: rpmbuild that combines upstream sources with a meta data and build instructions in a &quot;spec file&quot; and additional files and patches. It allows to bundle all this up into a source package and build the software into a binary package. The second part - the rpm utility - can then install, update or remove the packages after checking for consistency.</p> <h3>Design goals</h3>
<ul> <li>General purpose software management</li> <li>Building from pristine sources</li> <li>Unattended operation</li>
</ul> <ul> <li>for building packages</li> <li>for installing/updating/deleting packages</li>
</ul> <ul> <li>Reproducibility of builds and installs</li> <li>Verifiability of packages and installed software</li>
</ul> <h3>General purpose software management</h3>
<p>RPM differs from special purpose package managers - like those targeting a specific programming language - in trying to not make assumptions about how software looks like or gets packaged. Packaging software can be messy and RPM accommodates for that.</p>
<p>It still offers help to create a POSIX-like operation system. Macros parameterize locations to make the build instructions more generic and more easily transferable between distributions. Nevertheless RPM packages are targeting a specific distribution (and release thereof). They are typically not suited to be installed or even built elsewhere without tweaking. RPM acknowledges that different distributions have different goals, resulting in different design decisions. The specifics of the packages often reflect these.</p>
<p>RPM as a upstream project still tries to keep distributions from diverging unnecessarily but is aware that these differences are the reason distributions exist in the first place.</p> <h3>Rolling out (security) updates quickly</h3>
<p>Getting updates installed quickly is one of the main design goals. Many features and following design decisions are supporting this goal.</p> <h3>Packaging dependencies separately</h3>
<p>Libraries should be packaged separately and binaries should link to the version provided by system packages. Static linking is discouraged. This limits the number of packages that need updates or re-builds in case of a vulnerability.</p> <h3>Unattended operation</h3>
<p>Package installation and update is unattended and must not require user interaction. This allows automatically installing security - and other - updates.</p>
<p>Building the packages also runs unattended. This prevents user input from changing the output but also makes rebuilding packages - e.g. for changed dependencies - possible at large scale.</p> <h3>Clear update path</h3>
<p>Each package name creates an update path where packages with the same name and a newer version (technically Epoch-Version-Release) are an update for the packages with lower version. Packages are not allowed to make assumptions on what intermediate packages were installed or not.</p> <h3>Bundle Sources, Changes and Build instructions together</h3>
<p>Source packages bundle upstream sources, patches and build instructions into one entity. If changes need to be made everything needed is available, including a list of packages needed to run the build.</p> <h3>Separate Upstream Source from Patches</h3>
<p>Source packages are supposed to contain the unaltered upstream sources in a way that their checksum can be checked. All changes can be done by applying patches or running build scripts. This makes it easy to understand what the packager did to the software. This is important to be able to figure out where issues arise from and to see which issues are fixed in the package - even if the upstream version is still vulnerable.</p> <h3>Support backporting fixes</h3>
<p>A distribution often has a different approach to fixing software from an upstream project. Upstream projects are often content with fixing their latest release(s). Distribution often support a particular version of each software and need those to be fixed. The Sources and Patches approach makes handling this a lot easier (although it is lately being extended with the use of version control like <b><a href="/docs/linux/man/1-git/">git</a></b>(1)).</p> <h3>Allow 3rd party packages</h3>
<p>Although RPM is designed to package a whole distribution it explicitly supports 3rd parties to also provide packages without becoming part of the distribution and their processes.</p>
<p>Rpmbuild can be run locally without the use of a big build system. Dependencies are in large part automatic and target libraries inside the packages instead of relying on conventions like package names. This way 3rd party packages can be checked for compatibility beyond them just claiming that they target the distribution in question.</p>
<p>For proprietary softerware nosource packages allow to not ship the sources but only the build instructions to keep proprietary source private. They still can be used to generate binary packages in combination with the sources.</p> <h3>Handle all system files</h3>
<p>RPM takes ownership of all system files and their life cycle. While packages can copy files in their scriptlets at installation time this is strongly discouraged. Even files that are not actually shipped can be added to the package as <b>%ghost</b> files to allow RPM to handle them. All system files and directories should be owned by a package.</p>
<p>Scriptlets should be used sparingly. Most use cases - like updating caches and indexes - can be dealt with by using a central filetrigger. Although these files may get altered they still should be owned by a package.</p> <h3>Verify files</h3>
<p>RPM keeps checksums of all files it maintains. Packages have checksums and can and should be signed. Files that need to change on disk - like config files, databases or indexes - can be marked and are treated differently when being changed. While unchange config files may be replaced changed ones will be retained or backed up - depending on the way they have been packaged.</p> <h3>RPM in the Software handling stack</h3>
<p>RPM sees itself as filling specific layers in the software handling stack. It relies on build systems like make and the upstream provided build scripts to orchestrate the actual build and passes the acquiring and selection of the &quot;right&quot; packages up to updaters like <b><a href="/docs/linux/man/8-yum/">yum</a></b>(8), <b><a href="/docs/linux/man/8-dnf/">dnf</a></b>(8), <b>zypper</b>(8), etc.</p>
<p>The stack typically looks like this:</p>
<ul> <li>Upstream build scripts using tools like maker, cmake, ant, ...</li> <li>rpmbuild for running those via an <b>rpm-spec</b>(5) file</li> <li>Build systems for installing build dependencies and keeping track of build artifacts</li> <li>Package repositories offering binary packages</li> <li>Installers/Updaters selecting and downloading packages</li> <li>rpm checking for consistency and installing/updating the packages</li>
</ul>
<p>As such RPM is only a part in a larger set of tools and some users may never actually interact with RPM directly.</p> <h3>Levels of control</h3>
<p>Most things in RPM can be configured by macros. This allows different actors to set them and overwrite what was set previously.</p>
<p>Most basic are the defaults delivered by RPM upstream. Distributions are able to overwrite them by patching or providing new macro files. Packages can also ship macro files for other packages to use as BuildRequires. Finally most build related macros can also be overwritten in the <b>rpm-spec</b>(5) file - giving the packager the last word.</p>
<p>There are a few command line options to allow users to influence how packages are installed but their use is discouraged for the most part and packages should be installed as they are.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-rpm/">rpm</a></b>(8) <b><a href="/docs/linux/man/1-rpmbuild/">rpmbuild</a></b>(1) <b>rpm-spec</b>(5) <b>rpm-macros</b>(7) <b>rpm-scriptlets</b>(7)</p>
<p><b>http://www.rpm.org/</b></p>
