---

title: "nbplkup(1)"
name: "nbplkup"
section: "1"
letter: "n"
url: "/docs/linux/man/1-nbplkup/"
description: "nbplkup – look up registered AppleTalk entities on the network"
---

<p>nbplkup – look up registered AppleTalk entities on the network</p> <h2>Synopsis</h2>
<pre><code>nbplkup [-A address] [-D address] [-m Mac charset] [-r responses] [-s] [-f | -l] [nbpname]</code></pre><h2>Description</h2>
<p><b>nbplkup</b> displays up to <i>responses</i> (default 1000) entities registered on the AppleTalk network.</p>
<p>By default, it looks up all entities in the local zone. If <i>nbpname</i> is specified, the lookup can be filtered to only return entities matching that name.</p>
<p>This uses the Name-Binding Protocol (NBP) to interact with the AppleTalk network. <i>nbpname</i> is parsed by <b><a href="/docs/linux/man/3-nbp_name/">nbp_name</a></b>(3).</p> <h2>Options</h2>
<p><b>-A</b> <i>address</i></p> <p>Use <i>address</i> as the local address to be used for the lookup.</p> <p><b>-D</b> <i>address</i></p> <p>Use <i>address</i> as the destination address to send the lookup to.</p> <p><b>-m</b> <i>Mac charset</i></p> <p>Interpret strings in the given Macintosh character set. If not specified, nbplkup defaults to using MacRoman.</p> <p><b>-r</b> <i>responses</i></p> <p>Limit the number of responses to <i>responses</i> (default 1000).</p> <p><b>-s</b></p> <p>Print output in a script-friendly format: for each response, first the address is printed, followed by a single space, followed by the name and type, followed by a linefeed.</p> <p><b>-f</b></p> <p>Use a <i>FwdReq</i> operation for the lookup request instead of the default <i>BrRq</i>.</p>
<p>Cannot be used with -l.</p> <p><b>-l</b></p> <p>Use a <i>LkUp</i> operation for the lookup request instead of the default <i>BrRq</i>.</p>
<p>Cannot be used with -f.</p> <p><b>nbpname</b></p> <p>The NBP name to use.</p>
<p>The <i>nbpname</i> is a string of the form <i>obj:type@zone</i>, where <i>obj</i> is the object name, <i>type</i> is the type of the object, and <i>zone</i> is the zone name. The <i>obj</i> and <i>type</i> can be arbitrary strings, but the <i>zone</i> must be a valid zone name. An `<i>=</i>’ for the <i>object</i> or <i>type</i> matches anything, and an `<i>*</i>’ for <i>zone</i> means the local zone.</p> <h3>Notes</h3>
<p>A <i>BrRq</i> asks a router (by default the local atalkd instance) to propagate a lookup request across the entire AppleTalk internetwork. This is the default option because it is generally the most useful. If in doubt, use a <i>BrRq</i>.</p>
<p>A <i>LkUp</i> asks a node just about itself. It can be used either to query what names are bound on a specific node, or by specifying a broadcast destination, simulate the kind of lookup that is done on a routerless network.</p>
<p>A <i>FwdReq</i> asks a router to propagate the lookup to its directly connected networks that are members of the zone specified, but not to propagate it any further across the internetwork. This can be useful on large internetworks, or to troubleshoot caches on refractory nodes.</p> <h2>Environment Variables</h2>
<p>NBPLKUP</p> <p>default nbpname for nbplkup in format <i>obj:type@zone</i></p> <h2>Examples</h2>
<p>Find all devices of type <i>LaserWriter</i> in the local zone.</p>
<dl> 
 
<dd> <pre>example% nbplkup :LaserWriter
               Petoskey:LaserWriter        7942.129:218
             Gloucester:LaserWriter        8200.188:186
                 Rahway:LaserWriter        7942.2:138
             517 Center:LaserWriter        7942.2:132
                  ionia:LaserWriter        7942.2:136
     Evil DEC from Hell:LaserWriter        7942.2:130
              Hamtramck:LaserWriter        7942.2:134
         Iron Mountain :LaserWriter        7942.128:250
example%
</pre> </dd>
</dl>
<p>Find all devices of type <i>netatalk</i> in the local zone, providing script-friendly output.</p>
<dl> 
 
<dd> <pre>example% nbplkup -s :netatalk
5.42:4 netatalk-build:netatalk
4.162:4 prometheus:netatalk
8.31:4 Tiryns:netatalk
example%
</pre> </dd>
</dl> <h2>See also</h2>
<p><a href="/docs/linux/man/3-nbp_name/">nbp_name</a>(3), <a href="/docs/linux/man/1-nbprgstr/">nbprgstr</a>(1), <a href="/docs/linux/man/1-nbpunrgstr/">nbpunrgstr</a>(1), <a href="/docs/linux/man/8-atalkd/">atalkd</a>(8)</p> <h2>Author</h2>
<p>Contributors to the Netatalk Project (https://netatalk.io/contributors)</p>
