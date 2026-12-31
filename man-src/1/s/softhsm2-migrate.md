---

title: "softhsm2-migrate(1)"
name: "softhsm2-migrate"
section: "1"
letter: "s"
url: "/docs/linux/man/1-softhsm2-migrate/"
description: "softhsm2-migrate – SoftHSM v1 migration tool"
---

<p>softhsm2-migrate – SoftHSM v1 migration tool</p> <h2>SYNOPSIS</h2>
<pre><code>softhsm2-migrate --db path --token label [--pin PIN --no-public-key]</code></pre><h2>DESCRIPTION</h2>
<p><b>softhsm2-migrate</b> is a tool that can migrate SoftHSM v1 databases to PKCS#11. The default HSM is SoftHSM v2, but can be used with other PKCS#11 libraries by using the option <b>--module</b></p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--db <i>path</i></b></dt> 
<dd>The SoftHSM v1 database that is going to be migrated. The location of the token database can be found in the configuration file for SoftHSM v1.</dd> 
<dt><b>--help, <b>-h</b></b></dt> 
<dd>Show the help information.</dd> 
<dt><b>--module <i>path</i></b></dt> 
<dd>Use another PKCS#11 library than SoftHSM.</dd> 
<dt><b>--no-public-key</b></dt> 
<dd>Do not migrate the public key.</dd> 
<dt><b>--pin <i>PIN</i></b></dt> 
<dd>The <i>PIN</i> for the normal user.</dd> 
<dt><b>--serial <i>number</i></b></dt> 
<dd>Will use the token with a matching serial number.</dd> 
<dt><b>--slot <i>number</i></b></dt> 
<dd>The database will be migrated to this slot.</dd> 
<dt><b>--token <i>label</i></b></dt> 
<dd>Will use the token with a matching token label.</dd> 
<dt><b>--version, <b>-v</b></b></dt> 
<dd>Show the version info.</dd>
</dl> <h2>EXAMPLE</h2>
<p>A token database can be migrated with the following command:</p>
 <pre>softhsm2-migrate --db /home/user/token.db --token mytoken</pre> <h2>AUTHORS</h2>
<p>Written by Rickard Bellgrim, Francis Dupont, René Post, and Roland van Rijswijk.</p> <h2>SEE ALSO</h2>
<p><i><a href="/docs/linux/man/1-softhsm2-keyconv/">softhsm2-keyconv</a></i>(1), <i><a href="/docs/linux/man/1-softhsm2-util/">softhsm2-util</a></i>(1), <i><a href="/docs/linux/man/5-softhsm2-conf/">softhsm2.conf</a></i>(5)</p>
