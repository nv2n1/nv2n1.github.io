---
title: "Apache2::Directive(3)"
name: "apache2-directive"
section: "3"
letter: "a"
url: "/docs/linux/man/3-apache2-directive/"
description: "Apache2::Directive – Perl API for manipulating the Apache configuration tree"
---

<p>Apache2::Directive – Perl API for manipulating the Apache configuration tree</p> <h2>Synopsis</h2>
<pre><code>  use Apache2::Directive ();
  
  my $tree = Apache2::Directive::conftree();
  
  my $documentroot = $tree-&gt;lookup('DocumentRoot');
  
  my $vhost = $tree-&gt;lookup('VirtualHost', 'localhost:8000');
  my $servername = $vhost-&gt;{'ServerName'};
  
  use Data::Dumper;
  print Dumper $tree-&gt;as_hash;
  
  my $node = $tree;
  while ($node) {
      print $node-&gt;as_string;
  
      #do something with $node
  
      my $directive = $node-&gt;directive;
      my $args = $node-&gt;args;
      my $filename = $node-&gt;filename;
      my $line_num = $node-&gt;line_num;
  
      if (my $kid = $node-&gt;first_child) {
          $node = $kid;
      }
      elsif (my $next = $node-&gt;next) {
          $node = $next;
      }
      else {
          if (my $parent = $node-&gt;parent) {
              $node = $parent-&gt;next;
          }
          else {
              $node = undef;
          }
      }
  }</code></pre><h2>Description</h2>
<p>&quot;Apache2::Directive&quot; provides the Perl API for manipulating the Apache configuration tree</p> <h2>API</h2>
<p>&quot;Apache2::Directive&quot; provides the following functions and/or methods:</p> <h3>&quot;args&quot;</h3>
<p>Get the arguments for the current directive:</p>

<pre>  $args = $node-&gt;args();
</pre>
<dl> 
<dt>obj: $node ( &quot;Apache2::Directive object&quot; )</dt> 
 
<dt>ret: $args ( string )</dt> 
<dd>Arguments are separated by a whitespace in the string.</dd> 
<dt>since: 2.0.00</dt> 

</dl>
<p>For example, in <i>httpd.conf</i>:</p>

<pre>  PerlSwitches -M/opt/lib -M/usr/local/lib -wT
</pre>
<p>And later:</p>

<pre>  my $tree = Apache2::Directive::conftree();
  my $node = $tree-&gt;lookup('PerlSwitches');
  my $args = $node-&gt;args;
</pre>
<p>$args now contains the string &quot;-M/opt/lib -M/usr/local/lib -wT&quot;</p> <h3>&quot;as_hash&quot;</h3>
<p>Get a hash representation of the configuration tree, in a format suitable for inclusion in &lt;Perl&gt; sections.</p>

<pre>   $config_hash = $conftree-&gt;as_hash();
</pre>
<dl> 
<dt>obj: $conftree ( &quot;Apache2::Directive object&quot; )</dt> 
<dd>The config tree to stringify</dd> 
<dt>ret: $config_hash ( HASH reference )</dt> 
 
<dt>since: 2.0.00</dt> 

</dl>
<p>For example: in <i>httpd.conf</i>:</p>

<pre>  &lt;Location /test&gt;
    SetHandler perl-script
    PerlHandler Test::Module
  &lt;/Location&gt;
</pre>
<p>And later:</p>

<pre>  my $tree = Apache2::Directive::conftree();
  my $node = $tree-&gt;lookup('Location', '/test/');
  my $hash = $node-&gt;as_hash;
</pre>
<p>$hash now is:</p>

<pre>  {
    'SetHandler'  =&gt; 'perl-script',
    'PerlHandler' =&gt; 'Test::Module',
  }
</pre> <h3>&quot;as_string&quot;</h3>
<p>Get a string representation of the configuration node, in <i>httpd.conf</i> format.</p>

<pre>   $string = $node-&gt;as_string();
</pre>
<dl> 
<dt>obj: $node ( &quot;Apache2::Directive object&quot; )</dt> 
<dd>The config tree to stringify</dd> 
<dt>ret: $string ( string )</dt> 
 
<dt>since: 2.0.00</dt> 

</dl>
<p>For example: in <i>httpd.conf</i>:</p>

<pre>  &lt;Location /test&gt;
    SetHandler perl-script
    PerlHandler Test::Module
  &lt;/Location&gt;
</pre>
<p>And later:</p>

<pre>  my $tree = Apache2::Directive::conftree();
  my $node = $tree-&gt;lookup('Location', '/test/');
  my $string = $node-&gt;as_string;
</pre>
<p>$string is now:</p>

<pre>  SetHandler perl-script
  PerlHandler Test::Module
</pre> <h3>&quot;conftree&quot;</h3>
<p>Get the root of the configuration tree:</p>

<pre>  $conftree = Apache2::Directive::conftree();
</pre>
<dl> 
<dt>obj: &quot;Apache2::Directive&quot; ( class name )</dt> 
 
<dt>ret: $conftree ( &quot;Apache2::Directive object&quot; )</dt> 
 
<dt>since: 2.0.00</dt> 

</dl> <h3>&quot;directive&quot;</h3>
<p>Get the name of the directive in $node:</p>

<pre>  $name = $node-&gt;directive();
</pre>
<dl> 
<dt>obj: $node ( &quot;Apache2::Directive object&quot; )</dt> 
 
<dt>ret: $name ( string )</dt> 
 
<dt>since: 2.0.00</dt> 

</dl> <h3>&quot;filename&quot;</h3>
<p>Get the <i>filename</i> the configuration node was created from:</p>

<pre>  $filename = $node-&gt;filename();
</pre>
<dl> 
<dt>obj: $node ( &quot;Apache2::Directive object&quot; )</dt> 
 
<dt>ret: $filename ( string )</dt> 
 
<dt>since: 2.0.00</dt> 

</dl>
<p>For example:</p>

<pre>  my $tree = Apache2::Directive::conftree();
  my $node = $tree-&gt;lookup('VirtualHost', 'example.com');
  my $filename = $node-&gt;filename;
</pre>
<p>$filename is now the full path to the <i>httpd.conf</i> that VirtualHost was defined in.</p>
<p>If the directive was added with add_config(), the filename will be the path to the <i>httpd.conf</i> that trigerred that Perl code.</p> <h3>&quot;first_child&quot;</h3>
<p>Get the first child node of this directive:</p>

<pre>  $child_node = $node-&gt;first_child;
</pre>
<dl> 
<dt>obj: $node ( &quot;Apache2::Directive object&quot; )</dt> 
 
<dt>ret: $child_node ( &quot;Apache2::Directive object&quot; )</dt> 
<dd>Returns the first child node of $node, &quot;undef&quot; if there is none</dd> 
<dt>since: 2.0.00</dt> 

</dl> <h3>&quot;line_num&quot;</h3>
<p>Get the line number in a <i>filename</i> this node was created at:</p>

<pre>  $lineno = $node-&gt;line_num();
</pre>
<dl> 
<dt>obj: $node ( &quot;Apache2::Directive object&quot; )</dt> 
 
<dt>arg1: $lineno (integer)</dt> 
 
<dt>since: 2.0.00</dt> 

</dl> <h3>&quot;lookup&quot;</h3>
<p>Get the node(s) matching a certain value.</p>

<pre>  $node  = $conftree-&gt;lookup($directive, $args);
  @nodes = $conftree-&gt;lookup($directive, $args);
</pre>
<dl> 
<dt>obj: $conftree ( &quot;Apache2::Directive object&quot; )</dt> 
<dd>The config tree to stringify</dd> 
<dt>arg1: $directive ( string )</dt> 
<dd>The name of the directive to search for</dd> 
<dt>opt arg2: &quot;args&quot; ( string )</dt> 
<dd>Optional args to the directive to filter for</dd> 
<dt>ret: $string ( string / ARRAY of HASH refs )</dt> 
<dd>In LIST context, it returns all matching nodes. <p>In SCALAR context, it returns only the first matching node.</p> <p>If called with only $directive value, this method returns all nodes from that directive. For example:</p>  <pre>  @Alias = $conftree-&gt;lookup('Alias');
    </pre> <p>returns all nodes for &quot;Alias&quot; directives.</p> <p>If called with an extra $args argument, it returns only nodes where both the directive and the args matched. For example:</p>  <pre>  $VHost = $tree-&gt;lookup('VirtualHost', '_default_:8000');
    </pre> </dd> 
<dt>since: 2.0.00</dt> 

</dl> <h3>&quot;next&quot;</h3>
<p>Get the next directive node in the tree:</p>

<pre>  $next_node = $node-&gt;next();
</pre>
<dl> 
<dt>obj: $node ( &quot;Apache2::Directive object&quot; )</dt> 
 
<dt>ret: $next_node ( &quot;Apache2::Directive object&quot; )</dt> 
<dd>Returns the next sibling of $node, &quot;undef&quot; if there is none</dd> 
<dt>since: 2.0.00</dt> 

</dl> <h3>&quot;parent&quot;</h3>
<p>Get the parent node of this directive:</p>

<pre>  $parent_node = $node-&gt;parent();
</pre>
<dl> 
<dt>obj: $node ( &quot;Apache2::Directive object&quot; )</dt> 
 
<dt>ret: &quot;parent_node&quot; ( &quot;Apache2::Directive object&quot; )</dt> 
<dd>Returns the parent of $node, &quot;undef&quot; if this node is the root node</dd> 
<dt>since: 2.0.00</dt> 

</dl> <h2>See Also</h2>
<p>mod_perl 2.0 documentation.</p> <h2>Copyright</h2>
<p>mod_perl 2.0 and its core modules are copyrighted under The Apache Software License, Version 2.0.</p> <h2>Authors</h2>
<p>The mod_perl development team and numerous contributors.</p>
