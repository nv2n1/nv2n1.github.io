---
title: "apparmor_xattrs(7)"
name: "apparmor_xattrs"
section: "7"
letter: "a"
url: "/docs/linux/man/7-apparmor_xattrs/"
description: "apparmor_xattrs – AppArmor profile xattr(7) matching"
---

<p>apparmor_xattrs – AppArmor profile <a href="/docs/linux/man/7-xattr/">xattr</a>(7) matching</p> <h2>DESCRIPTION</h2>
<p>AppArmor profiles can conditionally match files based on the presence and value of extended attributes in addition to file path. The following profile applies to any file under &quot;/usr/bin&quot; where the &quot;security.apparmor&quot; extended attribute has the value &quot;trusted&quot;:</p>

<pre>        profile trusted /usr/bin/* xattrs=(security.apparmor=&quot;trusted&quot;) {
                # ...
        }
</pre>
<p>Note that &quot;security.apparmor&quot; and &quot;trusted&quot; are arbitrary, and profiles can match based on the value of any attribute.</p>
<p>The xattrs value may also contain a path regex:</p>

<pre>        profile trusted /usr/bin/* xattrs=(user.trust=&quot;tier/*&quot;) {
                # ...
        }
</pre>
<p>The <b><a href="/docs/linux/man/1-getfattr/">getfattr</a></b>(1) and <b><a href="/docs/linux/man/1-setfattr/">setfattr</a></b>(1) tools can be used to view and manage xattr values:</p>

<pre>        $ setfattr -n 'security.apparmor' -v 'trusted' /usr/bin/example-tool
        $ getfattr --absolute-names -d -m - /usr/bin/example-tool
        # file: usr/bin/example-tool
        security.apparmor=&quot;trusted&quot;
</pre>
<p>The priority of each profile is determined by the length of the path, then the number of xattrs specified. A more specific path is preferred over xattr matches:</p>

<pre>        # Highest priority, longest path.
        profile example1 /usr/bin/example-tool {
                # ...
        }
        # Lower priority than the longer path, but higher priority than a rule
        # with fewer xattr matches.
        profile example2 /usr/** xattrs=(
                security.apparmor=&quot;trusted&quot;
                user.domain=&quot;**&quot;
        ) {
                # ...
        }
        # Lowest priority. Same path length as the second profile, but has 
        # fewer xattr matches.
        profile example2 /usr/** {
                # ...
        }
</pre>
<p>xattr matching requires the following kernel feature:</p>

<pre>        /sys/kernel/security/apparmor/features/domain/attach_conditions/xattr
</pre> <h2>KNOWN ISSUES</h2>
<p>AppArmor profiles currently can't reliably match extended attributes with binary values such as security.evm and security.ima. In the future AppArmor may gain the ability to match based on the presence of certain attributes while ignoring their values.</p> <h2>SEE ALSO</h2>
<p><b>apparmor</b>(8), <b><a href="/docs/linux/man/8-apparmor_parser/">apparmor_parser</a></b>(8), <b><a href="/docs/linux/man/5-apparmor-d/">apparmor.d</a></b>(5), <b><a href="/docs/linux/man/7-xattr/">xattr</a></b>(7), <b>aa-autodep</b>(1), <b>clean</b>(1), <b><a href="/docs/linux/man/8-auditd/">auditd</a></b>(8), <b><a href="/docs/linux/man/1-getfattr/">getfattr</a></b>(1), <b><a href="/docs/linux/man/1-setfattr/">setfattr</a></b>(1), and &lt;https://wiki.apparmor.net&gt;.</p>
