---

title: "newgidmap(1)"
name: "newgidmap"
section: "1"
letter: "n"
url: "/docs/linux/man/1-newgidmap/"
description: "newgidmap – set the gid mapping of a user namespace"
---

<p>newgidmap – set the gid mapping of a user namespace</p> <h2>SYNOPSIS</h2>
<pre><code>newgidmap pid gid lowergid count [gid lowergid count [ ... ]]</code></pre><h2>DESCRIPTION</h2>
<p>The <b>newgidmap</b> sets /proc/[pid]/gid_map based on its command line arguments and the gids allowed. Subgid delegation can either be managed via /etc/subgid or through the configured NSS subid module. These options are mutually exclusive.</p>
<p>Note that the root group is not exempted from the requirement for a valid /etc/subgid entry.</p>
<p>After the pid argument, <b>newgidmap</b> expects sets of 3 integers:</p>
<p>gid</p>
<p>Beginning of the range of GIDs inside the user namespace.</p>
<p>lowergid</p>
<p>Beginning of the range of GIDs outside the user namespace.</p>
<p>count</p>
<p>Length of the ranges (both inside and outside the user namespace).</p>
<p><b>newgidmap</b> verifies that the caller is the owner of the process indicated by <b>pid</b> and that for each of the above sets, each of the GIDs in the range [lowergid, lowergid+count) is allowed to the caller according to /etc/subgid before setting /proc/[pid]/gid_map.</p>
<p>Note that newgidmap may be used only once for a given process.</p> <h2>OPTIONS</h2>
<p>There currently are no options to the <b>newgidmap</b> command.</p> <h2>FILES</h2>
<p>/etc/subgid</p>
<p>List of user's subordinate group IDs.</p>
<p>/proc/[pid]/gid_map</p>
<p>Mapping of gids from one between user namespaces.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/5-login-defs/">login.defs</a></b>(5), <b><a href="/docs/linux/man/8-newusers/">newusers</a></b>(8), <b><a href="/docs/linux/man/5-subgid/">subgid</a></b>(5), <b><a href="/docs/linux/man/8-useradd/">useradd</a></b>(8), <b><a href="/docs/linux/man/8-userdel/">userdel</a></b>(8), <b><a href="/docs/linux/man/8-usermod/">usermod</a></b>(8).</p>
