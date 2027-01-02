---
title: "Rex::Commands::Augeas(3)"
name: "rex-commands-augeas"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rex-commands-augeas/"
description: "Rex::Commands::Augeas – An augeas module for (R)?ex"
---

<p>Rex::Commands::Augeas – An augeas module for (R)?ex</p> <h2>DESCRIPTION</h2>
<p>This is a simple module to manipulate configuration files with the help of augeas.</p> <h2>SYNOPSIS</h2>
<pre><code> my $k = augeas exists =&gt; "/files/etc/hosts/*/ipaddr", "127.0.0.1";
 augeas insert =&gt; "/files/etc/hosts",
           label =&gt; "01",
           after =&gt; "/7",
           ipaddr =&gt; "192.168.2.23",
           canonical =&gt; "test";
 augeas dump =&gt; "/files/etc/hosts";
 augeas modify =&gt;
    "/files/etc/ssh/sshd_config/PermitRootLogin" =&gt; "without-password",
    on_change =&gt; sub {
       service ssh =&gt; "restart";
    };</code></pre><h2>EXPORTED FUNCTIONS</h2> <h3>augeas($action, @options)</h3>
<p>It returns 1 on success and 0 on failure.</p>
<p>Actions:</p>
<dl> 
<dt>modify</dt> 
<dd>This modifies the keys given in @options in $file.  <pre> augeas modify =&gt;
           &quot;/files/etc/hosts/7/ipaddr&quot;    =&gt; &quot;127.0.0.2&quot;,
           &quot;/files/etc/hosts/7/canonical&quot; =&gt; &quot;test01&quot;,
           on_change                      =&gt; sub { say &quot;I changed!&quot; };
    </pre> </dd> 
<dt>remove</dt> 
<dd>Remove an entry.  <pre> augeas remove    =&gt; &quot;/files/etc/hosts/2&quot;,
        on_change =&gt; sub { say &quot;I changed!&quot; };
    </pre> </dd> 
<dt>insert</dt> 
<dd>Insert an item into the file. Here, the order of the options is important. If the order is wrong it won't save your changes.  <pre> augeas insert =&gt; &quot;/files/etc/hosts&quot;,
           label     =&gt; &quot;01&quot;,
           after     =&gt; &quot;/7&quot;,
           ipaddr    =&gt; &quot;192.168.2.23&quot;,
           alias     =&gt; &quot;test02&quot;,
           on_change =&gt; sub { say &quot;I changed!&quot; };
    </pre> </dd> 
<dt>dump</dt> 
<dd>Dump the contents of a file to STDOUT.  <pre> augeas dump =&gt; &quot;/files/etc/hosts&quot;;
    </pre> </dd> 
<dt>exists</dt> 
<dd>Check if an item exists.  <pre> my $exists = augeas exists =&gt; &quot;/files/etc/hosts/*/ipaddr&quot; =&gt; &quot;127.0.0.1&quot;;
 if($exists) {
     say &quot;127.0.0.1 exists!&quot;;
 }
    </pre> </dd> 
<dt>get</dt> 
<dd>Returns the value of the given item.  <pre> my $val = augeas get =&gt; &quot;/files/etc/hosts/1/ipaddr&quot;;
    </pre> </dd>
</dl>
