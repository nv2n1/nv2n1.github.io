---
title: "ceph-authtool(8)"
name: "ceph-authtool"
section: "8"
letter: "c"
url: "/docs/linux/man/8-ceph-authtool/"
description: "ceph-authtool – ceph keyring manipulation tool"
---

<p>ceph-authtool – ceph keyring manipulation tool</p> <h2>SYNOPSIS</h2>
<pre><code>ceph-authtool keyringfile
[ -l | --list ]
[ -p | --print-key ]
[ -C | --create-keyring ]
[ -g | --gen-key ]
[ --gen-print-key ]
[ --import-keyring otherkeyringfile ]
[ -n | --name entityname ]
[ -a | --add-key base64_key ]
[ -t | --key-type KEY_TYPE ]
[ --cap subsystem capability ]
[ --caps capfile ]
[ --mode mode ]</code></pre><h2>DESCRIPTION</h2>
<p><b>ceph-authtool</b> is a utility to create, view, and modify a Ceph keyring file. A keyring file stores one or more Ceph authentication keys and possibly an associated capability specification. Each key is associated with an entity name, of the form <b>{client,mon,mds,osd}.name</b>.</p>
<p><b>WARNING</b> Ceph provides authentication and protection against man-in-the-middle attacks once secret keys are in place. However, data over the wire is not encrypted, which may include the messages used to configure said keys. The system is primarily intended to be used in trusted environments.</p> <h2>OPTIONS</h2> <dl> 
<dt><b>-l, --list</b></dt> 
<dd>will list all keys and capabilities present in the keyring</dd>
</dl><dl> 
<dt><b>-p, --print-key</b></dt> 
<dd>will print an encoded key for the specified entityname. This is suitable for the <b>mount -o secret=</b> argument</dd>
</dl><dl> 
<dt><b>-C, --create-keyring</b></dt> 
<dd>will create a new keyring, overwriting any existing keyringfile</dd>
</dl><dl> 
<dt><b>-g, --gen-key</b></dt> 
<dd>will generate a new secret key for the specified entityname</dd>
</dl><dl> 
<dt><b>--gen-print-key</b></dt> 
<dd>will generate a new secret key for the specified entityname, without altering the keyringfile, printing the secret to stdout</dd>
</dl><dl> 
<dt><b>--import-keyring *secondkeyringfile*</b></dt> 
<dd>will import the content of a given keyring to the keyringfile</dd>
</dl><dl> 
<dt><b>-n, --name *name*</b></dt> 
<dd>specify entityname to operate on</dd>
</dl><dl> 
<dt><b>-a, --add-key *base64_key*</b></dt> 
<dd>will add an encoded key to the keyring</dd>
</dl><dl> 
<dt><b>--cap *subsystem* *capability*</b></dt> 
<dd>will set the capability for given subsystem</dd>
</dl><dl> 
<dt><b>--caps *capsfile*</b></dt> 
<dd>will set all of capabilities associated with a given key, for all subsystems</dd>
</dl><dl> 
<dt><b>--mode *mode*</b></dt> 
<dd>will set the desired file mode to the keyring e.g: 0644, defaults to 0600</dd>
</dl><dl> 
<dt><b>--key-type *KEY_TYPE*</b></dt> 
<dd>Set the key-type for generated keys. Can be one of &quot;aes&quot;, &quot;aes256k&quot;, or &quot;preferred&quot; (Ceph operator chosen default). Defaults to &quot;preferred&quot;.</dd>
</dl><h2>CAPABILITIES</h2>
<p>The subsystem is the name of a Ceph subsystem: <b>mon</b>, <b>mds</b>, or <b>osd</b>.</p>
<p>The capability is a string describing what the given user is allowed to do. This takes the form of a comma separated list of allow clauses with a permission specifier containing one or more of rwx for read, write, and execute permission. The <b>allow *</b> grants full superuser permissions for the given subsystem.</p>
<p>For example:</p> 
<pre># can read, write, and execute objects
osd = &quot;allow rwx&quot;
# can access mds server
mds = &quot;allow&quot;
# can modify cluster state (i.e., is a server daemon)
mon = &quot;allow rwx&quot;
</pre>
<p>A librados user restricted to a single pool might look like:</p> 
<pre>mon = &quot;allow r&quot;
osd = &quot;allow rw pool foo&quot;
</pre>
<p>A client using rbd with read access to one pool and read/write access to another:</p> 
<pre>mon = &quot;allow r&quot;
osd = &quot;allow class-read object_prefix rbd_children, allow pool templates r class-read, allow pool vms rwx&quot;
</pre>
<p>A client mounting the file system with minimal permissions would need caps like:</p> 
<pre>mds = &quot;allow&quot;
osd = &quot;allow rw pool data&quot;
mon = &quot;allow r&quot;
</pre>
<h2>OSD CAPABILITIES</h2>
<p>In general, an osd capability follows the grammar:</p> 
<pre>osdcap  := grant[,grant...]
grant   := allow (match capspec | capspec match)
match   := [ pool[=]&lt;poolname&gt; | object_prefix &lt;prefix&gt;
            | namespace[=]&lt;rados-namespace&gt;
            | tag &lt;application-name&gt; &lt;key&gt;=&lt;value&gt; ]
capspec := * | [r][w][x] [class-read] [class-write]
</pre>
<p>The capspec determines what kind of operations the entity can perform:</p> 
<pre>r           = read access to objects
w           = write access to objects
x           = can call any class method (same as class-read class-write)
class-read  = can call class methods that are reads
class-write = can call class methods that are writes
* or &quot;all&quot;  = equivalent to rwx, plus the ability to run osd admin commands,
              i.e. ceph osd tell ...
</pre>
<p>The match criteria restrict a grant based on the pool being accessed. Grants are additive if the client fulfills the match condition. For example, if a client has the osd capabilities: &quot;allow r object_prefix prefix, allow w pool foo, allow x pool bar&quot;, then it has rw access to pool foo, rx access to pool bar, and r access to objects whose names begin with 'prefix' in any pool.</p> <h2>CAPS FILE FORMAT</h2>
<p>The caps file format consists of zero or more key/value pairs, one per line. The key and value are separated by an <b>=</b>, and the value must be quoted (with <b>'</b> or <b>&quot;</b>) if it contains any whitespace. The key is the name of the Ceph subsystem (<b>osd</b>, <b>mds</b>, <b>mon</b>), and the value is the capability string (see above).</p> <h2>EXAMPLE</h2>
<p>To create a new keyring containing a key for client.foo with a 0644 file mode:</p> 
<pre>ceph-authtool -C -n client.foo --gen-key keyring --mode 0644
</pre>
<p>To associate some capabilities with the key (namely, the ability to mount a Ceph file system):</p> 
<pre>ceph-authtool -n client.foo --cap mds 'allow' --cap osd 'allow rw pool=data' --cap mon 'allow r' keyring
</pre>
<p>To display the contents of the keyring:</p> 
<pre>ceph-authtool -l keyring
</pre>
<p>When mounting a Ceph file system, you can grab the appropriately encoded secret key with:</p> 
<pre>mount -t ceph serverhost:/ mountpoint -o name=foo,secret=`ceph-authtool -p -n client.foo keyring`
</pre>
<h2>AVAILABILITY</h2>
<p><b>ceph-authtool</b> is part of Ceph, a massively scalable, open-source, distributed storage system. Please refer to the Ceph documentation at &lt;https://docs.ceph.com&gt; for more information.</p> <h2>SEE ALSO</h2>
<p>ceph &lt;&gt;(8)</p> <h2>Copyright</h2>
<p>2010-2014, Inktank Storage, Inc. and contributors. Licensed under Creative Commons Attribution Share Alike 3.0 (CC-BY-SA-3.0)</p>
