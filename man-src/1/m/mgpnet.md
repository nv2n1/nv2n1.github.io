---
title: "mgpnet(1)"
name: "mgpnet"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mgpnet/"
description: "mgpnet – MagicPoint Netserver (provide MagicPoint presentation over the net)"
---

<p><code>mgpnet</code> – MagicPoint Netserver (provide MagicPoint presentation over the net)</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>mgpnet</code></td> <td>[arguments to mgp]</td> </tr>
</table><h2>DESCRIPTION</h2>
<p><code>mgpnet</code> is a small http server to be executed on the presenter's notebook computer. It lets audience read MagicPoint presentation foils on her notebook computers, over the net.</p>
<p>When a presenter performs a presentation, she should invoke <code>mgpnet</code> instead of <code>mgp</code>, with the same argument. <code>mgpnet</code> will become an http server running on tcp port 9999 (by default), and invokes <code>mgp</code> as a child process. By accessing URL <var>http://hostname:9999/</var>, audience will be able to read the MagicPoint window currently displayed on the presenter's notebook. The webpage provided by <code>mgpnet</code> is designed in &quot;client pull&quot; manner; audience's notebook will reload the page, several times a minute.</p>
<p>If no option is specified, <code>mgpnet</code> will print the URL to be accessed by the audience to the standard output. This is useful for indicating the URL to be accessed on the presentation, like:</p> <pre>%filter &quot;mgpnet&quot;
%endfilter</pre> <h2>TODO</h2>
<p>Be network conscious. Current implementation is too naive about CPU/network usage. Presenter's notebook may be overloaded if there's too many audiences.</p> <h2>SEE ALSO</h2>
<p>mgp(1), xwintoppm(1).</p> <h2>HISTORY</h2>
<p><code>mgpnet</code> was created by Jun-ichiro itojun Itoh &lt;itojun@itojun.org&gt;, on the day before the newyear's eve, 1997.</p>
