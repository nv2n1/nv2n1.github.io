---

title: "newuidmap(1)"
name: "newuidmap"
section: "1"
letter: "n"
url: "/docs/linux/man/1-newuidmap/"
description: "newuidmap – set the uid mapping of a user namespace"
---

<p>newuidmap – set the uid mapping of a user namespace</p> <h2>SYNOPSIS</h2>
<pre><code>newuidmap pid uid loweruid count [uid loweruid count [ ... ]]</code></pre><h2>DESCRIPTION</h2>
<p>The <b>newuidmap</b> sets /proc/[pid]/uid_map based on its command line arguments and the uids allowed. Subuid delegation can either be managed via /etc/subuid or through the configured NSS subid module. These options are mutually exclusive.</p>
<p>Note that the root user is not exempted from the requirement for a valid /etc/subuid entry.</p>
<p>After the pid argument, <b>newuidmap</b> expects sets of 3 integers:</p>
<p>uid</p>
<p>Beginning of the range of UIDs inside the user namespace.</p>
<p>loweruid</p>
<p>Beginning of the range of UIDs outside the user namespace.</p>
<p>count</p>
<p>Length of the ranges (both inside and outside the user namespace).</p>
<p><b>newuidmap</b> verifies that the caller is the owner of the process indicated by <b>pid</b> and that for each of the above sets, each of the UIDs in the range [loweruid, loweruid+count) is allowed to the caller according to /etc/subuid before setting /proc/[pid]/uid_map.</p>
<p>Note that newuidmap may be used only once for a given process.</p> <h2>OPTIONS</h2>
<p>There currently are no options to the <b>newuidmap</b> command.</p> <h2>FILES</h2>
<p>/etc/subuid</p>
<p>List of user's subordinate user IDs.</p>
<p>/proc/[pid]/uid_map</p>
<p>Mapping of uids from one between user namespaces.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/5-login-defs/">login.defs</a></b>(5), <b><a href="/docs/linux/man/8-newusers/">newusers</a></b>(8), <b><a href="/docs/linux/man/5-subuid/">subuid</a></b>(5), <b><a href="/docs/linux/man/8-useradd/">useradd</a></b>(8), <b><a href="/docs/linux/man/8-usermod/">usermod</a></b>(8), <b><a href="/docs/linux/man/8-userdel/">userdel</a></b>(8).</p>
