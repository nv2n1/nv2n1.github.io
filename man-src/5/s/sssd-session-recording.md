---
title: "sssd-session-recording(5)"
name: "sssd-session-recording"
section: "5"
letter: "s"
url: "/docs/linux/man/5-sssd-session-recording/"
description: "sssd-session-recording – Configuring session recording with SSSD"
---

<p>sssd-session-recording – Configuring session recording with SSSD</p> <h2>DESCRIPTION</h2>
<p>This manual page describes how to configure <b><a href="/docs/linux/man/8-sssd/">sssd</a></b>(8) to work with <b>tlog-rec-session</b>(8), a part of tlog package, to implement user session recording on text terminals. For a detailed configuration syntax reference, refer to the “FILE FORMAT” section of the <b><a href="/docs/linux/man/5-sssd-conf/">sssd.conf</a></b>(5) manual page.</p>
<p>SSSD can be set up to enable recording of everything specific users see or type during their sessions on text terminals. E.g. when users log in on the console, or via SSH. SSSD itself doesn't record anything, but makes sure tlog-rec-session is started upon user login, so it can record according to its configuration.</p>
<p>For users with session recording enabled, SSSD replaces the user shell with tlog-rec-session in NSS responses, and adds a variable specifying the original shell to the user environment, upon PAM session setup. This way tlog-rec-session can be started in place of the user shell, and know which actual shell to start, once it set up the recording.</p> <h2>CONFIGURATION OPTIONS</h2>
<p>These options can be used to configure the session recording.</p>
<p>scope (string)</p>
<p>One of the following strings specifying the scope of session recording:</p><p>&quot;none&quot;</p>
<p>No users are recorded.</p>
<p>&quot;some&quot;</p>
<p>Users/groups specified by <i>users</i> and <i>groups</i> options are recorded.</p>
<p>&quot;all&quot;</p>
<p>All users are recorded.</p>
<p>Default: &quot;none&quot;</p> <p>users (string)</p>
<p>A comma-separated list of users which should have session recording enabled. Matches user names as returned by NSS. I.e. after the possible space replacement, case changes, etc.</p><p>Default: Empty. Matches no users.</p> <p>groups (string)</p>
<p>A comma-separated list of groups, members of which should have session recording enabled. Matches group names as returned by NSS. I.e. after the possible space replacement, case changes, etc.</p><p>NOTE: using this option (having it set to anything) has a considerable performance cost, because each uncached request for a user requires retrieving and matching the groups the user is member of.</p>
<p>Default: Empty. Matches no groups.</p> <p>exclude_users (string)</p>
<p>A comma-separated list of users to be excluded from recording, only applicable with 'scope=all'.</p><p>Default: Empty. No users excluded.</p> <p>exclude_groups (string)</p>
<p>A comma-separated list of groups, members of which should be excluded from recording. Only applicable with 'scope=all'.</p><p>NOTE: using this option (having it set to anything) has a considerable performance cost, because each uncached request for a user requires retrieving and matching the groups the user is member of.</p>
<p>Default: Empty. No groups excluded.</p> <h2>EXAMPLE</h2>
<p>The following snippet of sssd.conf enables session recording for users &quot;contractor1&quot; and &quot;contractor2&quot;, and group &quot;students&quot;.</p>
 <pre>[session_recording]
scope = some
users = contractor1, contractor2
groups = students</pre>  <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-sssd/">sssd</a></b>(8), <b><a href="/docs/linux/man/5-sssd-conf/">sssd.conf</a></b>(5), <b><a href="/docs/linux/man/5-sssd-ldap/">sssd-ldap</a></b>(5), <b>sssd-ldap-attributes</b>(5), <b><a href="/docs/linux/man/5-sssd-krb5/">sssd-krb5</a></b>(5), <b><a href="/docs/linux/man/5-sssd-simple/">sssd-simple</a></b>(5), <b><a href="/docs/linux/man/5-sssd-ipa/">sssd-ipa</a></b>(5), <b><a href="/docs/linux/man/5-sssd-ad/">sssd-ad</a></b>(5), <b>sssd-idp</b>(5), <b><a href="/docs/linux/man/5-sssd-sudo/">sssd-sudo</a></b>(5), <b>sssd-session-recording</b>(5), <b><a href="/docs/linux/man/8-sss_cache/">sss_cache</a></b>(8), <b><a href="/docs/linux/man/8-sss_debuglevel/">sss_debuglevel</a></b>(8), <b><a href="/docs/linux/man/8-sss_obfuscate/">sss_obfuscate</a></b>(8), <b><a href="/docs/linux/man/8-sss_seed/">sss_seed</a></b>(8), <b><a href="/docs/linux/man/8-sssd_krb5_locator_plugin/">sssd_krb5_locator_plugin</a></b>(8), <b><a href="/docs/linux/man/1-sss_ssh_authorizedkeys/">sss_ssh_authorizedkeys</a></b>(1), <b><a href="/docs/linux/man/1-sss_ssh_knownhosts/">sss_ssh_knownhosts</a></b>(1), <b><a href="/docs/linux/man/5-sssd-ifp/">sssd-ifp</a></b>(5), <b><a href="/docs/linux/man/8-pam_sss/">pam_sss</a></b>(8). <b><a href="/docs/linux/man/5-sss_rpcidmapd/">sss_rpcidmapd</a></b>(5) <b>sssd-systemtap</b>(5)</p> <h2>AUTHORS</h2>
<p><b>The SSSD upstream - https://github.com/SSSD/sssd/</b></p>
