---

title: "nbpunrgstr(1)"
name: "nbpunrgstr"
section: "1"
letter: "n"
url: "/docs/linux/man/1-nbpunrgstr/"
description: "nbprgstr, nbpunrgstr – manage AppleTalk entry registration on the network"
---

<p>nbprgstr, nbpunrgstr – manage AppleTalk entry registration on the network</p> <h2>Synopsis</h2>
<p>nbprgstr [-A address] [-m Mac charset] [-p port] nbpname</p><p>nbpunrgstr [-A address] [-m Mac charset] nbpname</p><h2>Description</h2>
<p><b>nbprgstr</b> registers <i>nbpname</i> with <b><a href="/docs/linux/man/8-atalkd/">atalkd</a></b>(8), at the given <i>port</i>.</p>
<p><b>nbpunrgstr</b> informs <b>atalkd</b> that <i>nbpname</i> is no longer to be advertised.</p>
<p>This uses the Name-Binding Protocol (NBP) to interact with the AppleTalk network. <i>nbpname</i> is parsed by <b><a href="/docs/linux/man/3-nbp_name/">nbp_name</a></b>(3).</p> <h2>Options</h2>
<p><b>-A</b> <i>address</i></p> <p>Use <i>address</i> as the local address to be used for the lookup.</p> <p><b>-m</b> <i>Mac charset</i></p> <p>Interpret strings in the given Macintosh character set. If not specified, nbplkup defaults to using MacRoman.</p> <p><b>-p</b> <i>port</i></p> <p>Use <i>port</i> as the port to register the entity on.</p> <p><b>nbpname</b></p> <p>The NBP name to use.</p>
<p>The <i>nbpname</i> is a string of the form <i>obj:type@zone</i>, where <i>obj</i> is the object name, <i>type</i> is the type of the object, and <i>zone</i> is the zone name. The <i>obj</i> and <i>type</i> can be arbitrary strings, but the <i>zone</i> must be a valid zone name. An `<i>=</i>’ for the <i>object</i> or <i>type</i> matches anything, and an `<i>*</i>’ for <i>zone</i> means the local zone.</p> <h2>Examples</h2>
<p>Register an entity “myhost:Foobar” on the local zone, with DDP address 65280.68:</p>
<dl> 
 
<dd> <pre>example% nbprgstr -A 65280.68 myhost:Foobar
example% nbplkup
                        myhost:Foobar                             65280.68:128
example%
</pre> </dd>
</dl>
<p>Revoke the registration of the entity “myhost:Foobar”:</p>
<dl> 
 
<dd> <pre>example% nbpunrgstr myhost:Foobar
example% nbplkup
example%
</pre> </dd>
</dl> <h2>See also</h2>
<p><a href="/docs/linux/man/3-nbp_name/">nbp_name</a>(3), <a href="/docs/linux/man/1-nbplkup/">nbplkup</a>(1), <a href="/docs/linux/man/8-atalkd/">atalkd</a>(8)</p> <h2>Author</h2>
<p>Contributors to the Netatalk Project (https://netatalk.io/contributors)</p>
