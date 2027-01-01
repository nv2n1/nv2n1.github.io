---
title: "rpm-sysusers(7)"
name: "rpm-sysusers"
section: "7"
letter: "r"
url: "/docs/linux/man/7-rpm-sysusers/"
description: "rpm-sysusers – RPM native allocation of users and groups through sysusers.d(5)"
---

<p><b>rpm-sysusers</b> - RPM native allocation of users and groups through <b><a href="/docs/linux/man/5-sysusers-d/">sysusers.d</a></b>(5)</p> <h2>SYNOPSIS</h2>
<h3>Declaration</h3><p>%{_sysusersdir}/*.conf %{add_sysuser [-b] ENTRY}</p><h3>File format</h3><p>ENTRY # COMMENT</p><h3>Entry format</h3><p>u USERNAME UID GECOS HOMEDIR SHELL u USERNAME UID:GID GECOS HOMEDIR SHELL u USERNAME FILE GECOS HOMEDIR SHELL g GROUPNAME GID g GROUPNAME FILE m USERNAME GROUPNAME</p><h3>Notes</h3><ul> <li>Suffix <b>u</b> with an exclamation mark (<b>!</b>) to create a fully locked account (recommended)</li> <li>Use a dash (<b>-</b>) as <i>UID</i>/<i>GID</i> for automatic number allocation (recommended)</li> <li><i>FILE</i> is an absolute path to a file whose UID/GID should be used</li>
</ul><h2>DESCRIPTION</h2>
<p>RPM has native support for declarative user and group creation by integrating with the <b><a href="/docs/linux/man/5-sysusers-d/">sysusers.d</a></b>(5) format (introduced by systemd). Packagers only need to drop one or more files to <i>/usr/lib/sysusers.d/</i> and RPM will handle the rest, such as dependency generation and the invocation of <b><a href="/docs/linux/man/8-systemd-sysusers/">systemd-sysusers</a></b>(8) during the build and installation, respectively.</p>
<p>Vendors on non-systemd platforms can enable the feature by shipping any missing tools and configuring RPM accordingly (see <b>PORTABILITY</b> for details).</p>
<p>Note that for certain types of systemd services (such as transient or socket activated), it may be possible to avoid package level user/group allocation altogether by using <i>Dynamic Users</i> (see <b>DynamicUser=</b> in <b><a href="/docs/linux/man/5-systemd-exec/">systemd.exec</a></b>(5) and the URL in <b>SEE ALSO</b> for details).</p>
<p>Added: 4.19.0</p> <h2>DEPENDENCIES</h2>
<p>Packaged <b><a href="/docs/linux/man/5-sysusers-d/">sysusers.d</a></b>(5) files generate virtual provides for the users and/or groups they define. Similarly, any non-root ownership defined with <b>%attr()</b> or <b>%defattr()</b> in an <b>rpm-spec</b>(5) file generates virtual requires for the named users and/or groups. Both dependencies complement each other to ensure correct installation when a package relies on a user/group from another package.</p>
<p>Explicit group membership (the <b>m</b> sysusers.d directive) will also generate virtual requires for both the user and the group name in the originating package.</p>
<p>For more details on the mechanism itself, see <b>rpm-dependency-generators</b>(7).</p> <h2>LIMITATIONS</h2>
<p>Currently, RPM only supports the following sysusers.d directives:</p>
<ul> <li><b>u</b> and <b>g</b> (Added: 4.19.0)</li> <li><b>m</b> (Added: 4.20.0)</li> <li><b>u!</b> (Added: 4.20.1)</li>
</ul>
<p>Other directives, if used, will be ignored. If such are needed, the package has to call <b><a href="/docs/linux/man/8-systemd-sysusers/">systemd-sysusers</a></b>(8) with the correct arguments manually.</p> <h2>PORTABILITY</h2>
<p>RPM provides a number of macros to enable vendors and packagers to implement the declarative user and group integration on platforms that do not ship with the default systemd tooling. Note, however, that some of these tunables may need tweaking even on platforms with systemd.</p> <h3>Vendors</h3>
<p><b>%__systemd_sysusers</b> <i>PATH</i></p>
<p>Path to the <b><a href="/docs/linux/man/8-systemd-sysusers/">systemd-sysusers</a></b>(8) executable or a compatible program.</p><p>On systemd native platforms, set <i>PATH</i> to the <b><a href="/docs/linux/man/8-systemd-sysusers/">systemd-sysusers</a></b>(8) program, typically at <i>/usr/bin/systemd-sysusers</i>. Note that the program may also be shipped by a standalone package with no systemd dependencies (such as <b>systemd-standalone-sysusers</b> on Fedora Linux) which makes it useful in containers or similar environments.</p>
<p>RPM ships with a replacement shell script that calls the standard UNIX tools such as <b><a href="/docs/linux/man/8-useradd/">useradd</a></b>(8) or <b><a href="/docs/linux/man/8-groupadd/">groupadd</a></b>(8) for account creation. The script is installed at <b>%{_rpmconfigdir}</b><i>/sysusers.sh</i> and can be used on platforms where the original program is not available.</p>
<p>On platforms without the standard UNIX account tools, a custom script or program can be written, which must:</p>
<ul> <li>Process <b><a href="/docs/linux/man/5-sysusers-d/">sysusers.d</a></b>(5) entries on standard input</li> <li>Create or modify users and groups accordingly</li> <li>Never delete any users or groups</li> <li>Handle the <b>--root</b> and <b>--replace</b> options like the original program</li> <li>Avoid changing the host if <b>--root</b> is used</li>
</ul> <p><b>%_sysusersdir</b> <i>PATH</i></p>
<p>Path to the drop-in directory where packages are supposed to install the <b><a href="/docs/linux/man/5-sysusers-d/">sysusers.d</a></b>(5) files. Defaults to <i>/usr/lib/sysusers.d</i>.</p> <h3>Packagers</h3>
<p><b>%add_sysusers</b> [<b>-b</b>] <i>ENTRY</i></p>
<p>Interpret <i>ENTRY</i> as if written in a <b><a href="/docs/linux/man/5-sysusers-d/">sysusers.d</a></b>(5) file and expand to a (bare) dependency string as described in <b>Encoding</b>. <i>ENTRY</i> denotes the individual fields passed as macro arguments.</p><p>When used with <b>-b</b>, expand to a <b>b</b>are dependency string. This form can be used to implement <b>rpm-dependency-generators</b>(7) for <b><a href="/docs/linux/man/5-sysusers-d/">sysusers.d</a></b>(5) files. RPM ships with such a generator (<i>sysusers.attr</i>) installed by default.</p>
<p>When used without <b>-b</b>, expand to a dependency string and prefix it with the appropriate dependency tag for use in <b>rpm-spec</b>(5) files. This form can be used in the (sub)package context of a spec file, to declare users and/or groups directly, without having to package <b><a href="/docs/linux/man/5-sysusers-d/">sysusers.d</a></b>(5) files. It is mainly intended for development purposes, and is discouraged otherwise since it conflicts with the original <b><a href="/docs/linux/man/5-sysusers-d/">sysusers.d</a></b>(5) scheme (see also <b>TECHNICAL DETAILS</b>).</p> <h2>COMPATIBILITY</h2> <h3>Vendors</h3>
<p>By default, the generated virtual requires are <i>hard</i> dependencies. This can be problematic when upgrading an existing distribution to RPM 4.19, however, so it is possible to weaken these requires into recommends, by setting <b>%_use_weak_usergroup_deps</b> to <b>1</b> in the <b>rpmbuild-config</b>(5).</p> <h2>TECHNICAL DETAILS</h2> <h3>Encoding</h3>
<p>RPM will generate any combination of the following virtual provides based on, and attached to, the packaged <b><a href="/docs/linux/man/5-sysusers-d/">sysusers.d</a></b>(5) file(s):</p>
<p><b>user(</b><i>username</i><b>) = </b><i>base64</i> <br/> <b>group(</b><i>groupname</i><b>) </b>[<b>= </b><i>base64</i>] <br/> <b>groupmember(</b><i>username</i><b>/</b><i>groupname</i><b>) = </b><i>base64</i></p>
<p><i>base64</i> is a base64 encoded representation of the given sysusers.d entry, with the input <b>\0</b>-padded as needed, in order to avoid the base64 native <b>=</b> padding in the output, which is illegal in an EVR string.</p>
<p>For example, the following sysusers.d entry:</p>
 <pre>u dnsmasq - &quot;Dnsmasq DHCP and DNS server&quot; /var/lib/dnsmasq</pre> <p>would emit the following provides attached to the originating file:</p>
 <pre>user(dnsmasq) = dSBkbnNtYXNxIC0gIkRuc21hc3EgREhDUCBhbmQgRE5TIHNlcnZlciIgL3Zhci9saWIvZG5zbWFzcQAA
group(dnsmasq)</pre> <p>As <b><a href="/docs/linux/man/8-systemd-sysusers/">systemd-sysusers</a></b>(8) implicitly creates a matching group for any created users, the group provides does not have an EVR here. Only explicitly created groups will have the encoded sysusers.d entry as an EVR.</p>
<p>Entries adding users to groups, such as:</p>
 <pre>m klangd klong</pre> <p>will create a provides:</p>
 <pre>groupmember(klangd/klong) = bSBrbGFuZ2Qga2xvbmcA</pre> <p>They will also create two requires (or recommends if <b>%_use_weak_usergroup_deps</b> is set to <b>1</b>):</p>
 <pre>group(klong)
user(klangd)</pre> <p>to make sure the packages creating the user and group are installed first.</p> <h3>Decoding</h3>
<p>When RPM installs a package with virtual provides as described in <b>ENCODING</b>, it decodes their EVR strings back from base64 to the original sysusers.d entries, and groups them by their source file. Then, it runs the <b><a href="/docs/linux/man/8-systemd-sysusers/">systemd-sysusers</a></b>(8) program once for each source file, with <b>--replace</b> pointing to the path of the source file when installed, and passes the decoded entries pertaining to that file on standard input. The program then creates new, or modifies existing, users and groups on the system, according to those entries.</p>
<p>Since the above process happens before the payload is unpacked to disk, packages can ship files owned by their own users and groups.</p>
<p>Virtual provides generated with the <b>%add_sysuser</b> macro in <b>rpm-spec</b>(5) files are package-level, with no source files to group them by. Thus, RPM does not use <b>--replace</b> when calling <b><a href="/docs/linux/man/8-systemd-sysusers/">systemd-sysusers</a></b>(8) for such entries. That may cause unintended behavior since the program then gives the entries on standard input higher priority than any <b><a href="/docs/linux/man/5-sysusers-d/">sysusers.d</a></b>(5) overrides that the administrator may have configured on the system.</p>
<p>Note that the packaged <b><a href="/docs/linux/man/5-sysusers-d/">sysusers.d</a></b>(5) files, if any, are installed as normal, but do not participate in the user/group creation itself. They simply serve as static definition files for reconstructing <b>/etc/passwd</b> and <b>/etc/group</b> later, as per <b><a href="/docs/linux/man/5-sysusers-d/">sysusers.d</a></b>(5).</p> <h2>TROUBLESHOOTING</h2>
<p><b>rpm -q </b>{<b>--provides</b>|<b>--requires</b>} <i>PACKAGE_NAME</i> <b>| grep</b> <b>'^\(user(\|group(\|groupmember(\)'</b></p>
<p>Display the virtual user/group/groupmember provides/requires of <i>PACKAGE_NAME</i>.</p>
<p><b>rpm -q --queryformat '[%{SYSUSERS}\n]' </b><i>PACKAGE_NAME</i></p>
<p>Display the original sysusers.d entries decoded from the virtual provides of <i>PACKAGE_NAME</i> by using <b>rpm-queryformat</b>(7).</p> <h2>EXAMPLES</h2> <h3>Example 1. Packaging a <a href="/docs/linux/man/5-sysusers-d/">sysusers.d</a>(5) file</h3>
<p>Consider a <i>dnsmasq.spec</i> file with the following contents (irrelevant parts ellipsized or omitted):</p>
 <pre>%install
mkdir -p ${RPM_BUILD_ROOT}/%{_var}/lib/dnsmasq
mkdir -p ${RPM_BUILD_ROOT}/%{_sysusersdir}
cat &lt;&lt; EOF &gt; ${RPM_BUILD_ROOT}/%{_sysusersdir}/dnsmasq.conf
u dnsmasq - &quot;Dnsmasq DHCP and DNS server&quot; /var/lib/dnsmasq
EOF
[...]
%files
%dir %attr(0755,root,dnsmasq) %{_var}/lib/dnsmasq
%{_sysusersdir}/dnsmasq.conf
[...]</pre> <p>When the package is built, it will contain the following requires and provides:</p>
 <pre>$ rpm -qp --requires /path/to/dnsmasq.rpm
group(dnsmasq)
[...]
$ rpm -qp --provides /path/to/dnsmasq.rpm
group(dnsmasq)
user(dnsmasq) = dSBkbnNtYXNxIC0gIkRuc21hc3EgREhDUCBhbmQgRE5TIHNlcnZlciIgL3Zhci9saWIvZG5zbWFzcQAA
[...]</pre> <p>Finally, when the package is installed, RPM will create the <b>dnsmasq</b> user and group automatically, and the <i>/var/lib/dnsmasq</i> directory installed by the package itself will be owned by that group as per the spec file:</p>
 <pre>$ getent passwd dnsmasq
dnsmasq:x:999:999:Dnsmasq DHCP and DNS server:/var/lib/dnsmasq:/usr/sbin/nologin
$ getent group dnsmasq
dnsmasq:x:999:
$ stat -c '%G:%g' /var/lib/dnsmasq
dnsmasq:999</pre> <p>The original <b><a href="/docs/linux/man/5-sysusers-d/">sysusers.d</a></b>(5) file will be installed as normal:</p>
 <pre>$ rpm -ql dnsmasq | grep sysusers
/usr/lib/sysusers.d/dnsmasq.conf
$ cat /usr/lib/sysusers.d/dnsmasq.conf
u dnsmasq - &quot;Dnsmasq DHCP and DNS server&quot; /var/lib/dnsmasq</pre> <h3>Example 2. Declaring a sysusers.d entry manually</h3>
<p>Consider a <i>dnsmasq.spec</i> file with the following contents starting just below the preamble block (irrelevant parts ellipsized or omitted):</p>
 <pre>%{add_sysuser u dnsmasq - &quot;Dnsmasq DHCP and DNS server&quot; /var/lib/dnsmasq}
[...]
%files
%dir %attr(0755,root,dnsmasq) %{_var}/lib/dnsmasq
[...]</pre> <p>Building and installing this package will have the same effect as described in <b>Example 1</b>. The only difference is that, in this example, no <b><a href="/docs/linux/man/5-sysusers-d/">sysusers.d</a></b>(5) file is packaged or installed.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-rpm/">rpm</a></b>(8), <b>rpmbuild-config</b>(5), <b>rpm-spec</b>(5), <b>rpm-scriptlets</b>(7), <b>rpm-dependency-generators</b>(7), <b><a href="/docs/linux/man/5-sysusers-d/">sysusers.d</a></b>(5), <b><a href="/docs/linux/man/8-systemd-sysusers/">systemd-sysusers</a></b>(8), <b><a href="/docs/linux/man/5-systemd-exec/">systemd.exec</a></b>(5), <b><a href="/docs/linux/man/8-useradd/">useradd</a></b>(8), <b><a href="/docs/linux/man/8-groupadd/">groupadd</a></b>(8)</p>
<p><b>https://0pointer.net/blog/dynamic-users-with-systemd.html</b></p>
