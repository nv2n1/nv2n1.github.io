---
title: "podman-container-prune(1)"
name: "podman-container-prune"
section: "1"
letter: "p"
url: "/docs/linux/man/1-podman-container-prune/"
description: "podman-container-prune – Remove all stopped containers from local storage"
---

<p>podman-container-prune – Remove all stopped containers from local storage</p>
 <h2>SYNOPSIS</h2>
<pre><code>podman container prune [options]</code></pre><h2>DESCRIPTION</h2>
<p><b>podman container prune</b> removes all stopped containers from local storage.</p>
 <h2>OPTIONS</h2> <h3><b>--filter</b>=<i>filters</i></h3>
<p>Provide filter values.</p>

<p>The <i>filters</i> argument format is of <b>key=value</b>. If there is more than one <i>filter</i>, then pass multiple OPTIONS: <b>--filter</b> <i>foo=bar</i> <b>--filter</b> <i>bif=baz</i>.</p>

<p>Supported filters:</p>

<table border="1" style="border-style: solid;"> <tr> <td><b>Filter</b></td> <td><b>Description</b></td> </tr> <tr> <td>label</td> <td>Only remove containers, with (or without, in the case of label!=[...] is used) the specified labels.</td> </tr> <tr> <td>until</td> <td>Only remove containers created before given timestamp.</td> </tr>
</table>

<p>The <b>label</b> <i>filter</i> accepts two formats. One is the <b>label</b>=<i>key</i> or <b>label</b>=<i>key</i>=<i>value</i>, which removes containers with the specified labels. The other format is the <b>label!</b>=<i>key</i> or <b>label!</b>=<i>key</i>=<i>value</i>, which removes containers without the specified labels.</p>

<p>The <b>until</b> <i>filter</i> can be Unix timestamps, date formatted timestamps, or Go duration strings (e.g. 10m, 1h30m) computed relative to the machine’s time.</p>
 <h3><b>--force</b>, <b>-f</b></h3>
<p>Do not provide an interactive prompt for container removal. <br/> The default is <b>false</b>.</p>

<p><b>-h</b>, <b>--help</b></p>

<p>Print usage statement. <br/> The default is <b>false</b>.</p>
 <h2>EXAMPLES</h2>
<p>Remove all stopped containers from local storage:</p>

<pre>$ podman container prune
WARNING! This will remove all stopped containers.
Are you sure you want to continue? [y/N] y
878392adf2e6c5c9bb1fc19b69d37d2e98c8abf9d539c0bce4b15b46bbcce471
37664467fbe3618bf9479c34393ac29c02696675addf1750f9e346581636cde7
ed0c6468b8e1cb641b4621d1fe30cb477e1fefc5c0bceb66feaf2f7cb50e5962
6ac6c8f0067b7a4682e6b8e18902665b57d1a0e07e885d9abcd382232a543ccd
fff1c5b6c3631746055ec40598ce8ecaa4b82aef122f9e3a85b03b55c0d06c23
602d343cd47e7cb3dfc808282a9900a3e4555747787ec6723bb68cedab8384d5
</pre>

<p>Remove all stopped containers from local storage without confirmation:</p>

<pre>$ podman container prune -f
878392adf2e6c5c9bb1fc19b69d37d2e98c8abf9d539c0bce4b15b46bbcce471
37664467fbe3618bf9479c34393ac29c02696675addf1750f9e346581636cde7
ed0c6468b8e1cb641b4621d1fe30cb477e1fefc5c0bceb66feaf2f7cb50e5962
6ac6c8f0067b7a4682e6b8e18902665b57d1a0e07e885d9abcd382232a543ccd
fff1c5b6c3631746055ec40598ce8ecaa4b82aef122f9e3a85b03b55c0d06c23
602d343cd47e7cb3dfc808282a9900a3e4555747787ec6723bb68cedab8384d5
</pre>

<p>Remove all stopped containers from local storage created before the last 10 minutes:</p>

<pre>$ podman container prune --filter until=&quot;10m&quot;
WARNING! This will remove all stopped containers.
Are you sure you want to continue? [y/N] y
3d366295e33d8cc612c4d873199bacadd55088d90d17dcafaa9a2d317ad50b4e
</pre>
 <h2>SEE ALSO</h2>
<p><b>podman(1)</b>, <b>podman-ps(1)</b></p>
 <h2>HISTORY</h2>
<p>December 2018, Originally compiled by Brent Baude bbaude@redhat.com ⟨mailto:bbaude@redhat.com⟩ <br/> December 2020, converted filter information from docs.docker.com documentation by Dan Walsh dwalsh@redhat.com ⟨mailto:dwalsh@redhat.com⟩</p>
