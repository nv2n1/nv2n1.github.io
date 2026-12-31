---
title: "sss_cache(8)"
name: "sss_cache"
section: "8"
letter: "s"
url: "/docs/linux/man/8-sss_cache/"
description: "sss_cache – perform cache cleanup"
---

<p>sss_cache – perform cache cleanup</p> <h2>SYNOPSIS</h2>
<pre><code>sss_cache [options]</code></pre><h2>DESCRIPTION</h2>
<p><b>sss_cache</b> invalidates records in SSSD cache. Invalidated records are forced to be reloaded from server as soon as related SSSD backend is online. Options that invalidate a single object only accept a single provided argument.</p> <h2>OPTIONS</h2>
<p><b>-E</b>,<b>--everything</b></p>
<p>Invalidate all cached entries.</p>
<p><b>-u</b>,<b>--user</b> <i>login</i></p>
<p>Invalidate specific user.</p>
<p><b>-U</b>,<b>--users</b></p>
<p>Invalidate all user records. This option overrides invalidation of specific user if it was also set.</p>
<p><b>-g</b>,<b>--group</b> <i>group</i></p>
<p>Invalidate specific group.</p>
<p><b>-G</b>,<b>--groups</b></p>
<p>Invalidate all group records. This option overrides invalidation of specific group if it was also set.</p>
<p><b>-n</b>,<b>--netgroup</b> <i>netgroup</i></p>
<p>Invalidate specific netgroup.</p>
<p><b>-N</b>,<b>--netgroups</b></p>
<p>Invalidate all netgroup records. This option overrides invalidation of specific netgroup if it was also set.</p>
<p><b>-s</b>,<b>--service</b> <i>service</i></p>
<p>Invalidate specific service.</p>
<p><b>-S</b>,<b>--services</b></p>
<p>Invalidate all service records. This option overrides invalidation of specific service if it was also set.</p>
<p><b>-a</b>,<b>--autofs-map</b> <i>autofs-map</i></p>
<p>Invalidate specific autofs maps.</p>
<p><b>-A</b>,<b>--autofs-maps</b></p>
<p>Invalidate all autofs maps. This option overrides invalidation of specific map if it was also set.</p>
<p><b>-h</b>,<b>--ssh-host</b> <i>hostname</i></p>
<p>Invalidate SSH public keys of a specific host.</p>
<p><b>-H</b>,<b>--ssh-hosts</b></p>
<p>Invalidate SSH public keys of all hosts. This option overrides invalidation of SSH public keys of specific host if it was also set.</p>
<p><b>-r</b>,<b>--sudo-rule</b> <i>rule</i></p>
<p>Invalidate particular sudo rule.</p>
<p><b>-R</b>,<b>--sudo-rules</b></p>
<p>Invalidate all cached sudo rules. This option overrides invalidation of specific sudo rule if it was also set.</p>
<p><b>-d</b>,<b>--domain</b> <i>domain</i></p>
<p>Restrict invalidation process only to a particular domain.</p>
<p><b>-?</b>,<b>--help</b></p>
<p>Display help message and exit.</p> <h2>EFFECTS ON THE FAST MEMORY CACHE</h2>
<p><b>sss_cache</b> also invalidates the memory cache. Since the memory cache is a file which is mapped into the memory of each process which called SSSD to resolve users or groups the file cannot be truncated. A special flag is set in the header of the file to indicate that the content is invalid and then the file is unlinked by SSSD's NSS responder and a new cache file is created. Whenever a process is now doing a new lookup for a user or a group it will see the flag, close the old memory cache file and map the new one into its memory. When all processes which had opened the old memory cache file have closed it while looking up a user or a group the kernel can release the occupied disk space and the old memory cache file is finally removed completely.</p>
<p>A special case is long running processes which are doing user or group lookups only at startup, e.g. to determine the name of the user the process is running as. For those lookups the memory cache file is mapped into the memory of the process. But since there will be no further lookups this process would never detect if the memory cache file was invalidated and hence it will be kept in memory and will occupy disk space until the process stops. As a result calling <b>sss_cache</b> might increase the disk usage because old memory cache files cannot be removed from the disk because they are still mapped by long running processes.</p>
<p>A possible work-around for long running processes which are looking up users and groups only at startup or very rarely is to run them with the environment variable SSS_NSS_USE_MEMCACHE set to &quot;NO&quot; so that they won't use the memory cache at all and not map the memory cache file into the memory. In general a better solution is to tune the cache timeout parameters so that they meet the local expectations and calling <b>sss_cache</b> is not needed.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-sssd/">sssd</a></b>(8), <b><a href="/docs/linux/man/5-sssd-conf/">sssd.conf</a></b>(5), <b><a href="/docs/linux/man/5-sssd-ldap/">sssd-ldap</a></b>(5), <b>sssd-ldap-attributes</b>(5), <b><a href="/docs/linux/man/5-sssd-krb5/">sssd-krb5</a></b>(5), <b><a href="/docs/linux/man/5-sssd-simple/">sssd-simple</a></b>(5), <b><a href="/docs/linux/man/5-sssd-ipa/">sssd-ipa</a></b>(5), <b><a href="/docs/linux/man/5-sssd-ad/">sssd-ad</a></b>(5), <b>sssd-idp</b>(5), <b><a href="/docs/linux/man/5-sssd-sudo/">sssd-sudo</a></b>(5), <b>sssd-session-recording</b>(5), <b><a href="/docs/linux/man/8-sss_cache/">sss_cache</a></b>(8), <b><a href="/docs/linux/man/8-sss_debuglevel/">sss_debuglevel</a></b>(8), <b><a href="/docs/linux/man/8-sss_obfuscate/">sss_obfuscate</a></b>(8), <b><a href="/docs/linux/man/8-sss_seed/">sss_seed</a></b>(8), <b><a href="/docs/linux/man/8-sssd_krb5_locator_plugin/">sssd_krb5_locator_plugin</a></b>(8), <b><a href="/docs/linux/man/1-sss_ssh_authorizedkeys/">sss_ssh_authorizedkeys</a></b>(1), <b>sss_ssh_knownhosts</b>(1), <b><a href="/docs/linux/man/5-sssd-ifp/">sssd-ifp</a></b>(5), <b><a href="/docs/linux/man/8-pam_sss/">pam_sss</a></b>(8). <b><a href="/docs/linux/man/5-sss_rpcidmapd/">sss_rpcidmapd</a></b>(5) <b>sssd-systemtap</b>(5)</p> <h2>AUTHORS</h2>
<p><b>The SSSD upstream - https://github.com/SSSD/sssd/</b></p>
