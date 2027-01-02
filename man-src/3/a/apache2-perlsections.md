---
title: "Apache2::PerlSections(3)"
name: "apache2-perlsections"
section: "3"
letter: "a"
url: "/docs/linux/man/3-apache2-perlsections/"
description: "Apache2::PerlSections – write Apache configuration files in Perl"
---

<p>Apache2::PerlSections – write Apache configuration files in Perl</p> <h2>Synopsis</h2>
<pre><code>  &lt;Perl&gt;
  @PerlModule = qw(Mail::Send Devel::Peek);
  
  #run the server as whoever starts it
  $User  = getpwuid(&gt;) || &gt;;
  $Group = getgrgid()) || );
  
  $ServerAdmin = $User;
  
  &lt;/Perl&gt;</code></pre><h2>Description</h2>
<p>With &quot;&lt;Perl&gt;&quot;...&quot;&lt;/Perl&gt;&quot; sections, it is possible to configure your server entirely in Perl.</p>
<p>&quot;&lt;Perl&gt;&quot; sections can contain <i>any</i> and as much Perl code as you wish. These sections are compiled into a special package whose symbol table mod_perl can then walk and grind the names and values of Perl variables/structures through the Apache core configuration gears.</p>
<p>Block sections such as &quot;&lt;Location&gt;&quot;..&quot;&lt;/Location&gt;&quot; are represented in a %Location hash, e.g.:</p>

<pre>  &lt;Perl&gt;
  $Location{&quot;/~dougm/&quot;} = {
    AuthUserFile   =&gt; '/tmp/htpasswd',
    AuthType       =&gt; 'Basic',
    AuthName       =&gt; 'test',
    DirectoryIndex =&gt; [qw(index.html index.htm)],
    Limit          =&gt; {
        &quot;GET POST&quot;    =&gt; {
            require =&gt; 'user dougm',
        }
    },
  };
  &lt;/Perl&gt;
</pre>
<p>If an Apache directive can take two or three arguments you may push strings (the lowest number of arguments will be shifted off the @list) or use an array reference to handle any number greater than the minimum for that directive:</p>

<pre>  push @Redirect, &quot;/foo&quot;, &quot;http://www.foo.com/&quot;;
  
  push @Redirect, &quot;/imdb&quot;, &quot;http://www.imdb.com/&quot;;
  
  push @Redirect, [qw(temp &quot;/here&quot; &quot;http://www.there.com&quot;)];
</pre>
<p>Other section counterparts include %VirtualHost, %Directory and %Files.</p>
<p>To pass all environment variables to the children with a single configuration directive, rather than listing each one via &quot;PassEnv&quot; or &quot;PerlPassEnv&quot;, a &quot;&lt;Perl&gt;&quot; section could read in a file and:</p>

<pre>  push @PerlPassEnv, [$key =&gt; $val];
</pre>
<p>or</p>

<pre>  Apache2-&gt;httpd_conf(&quot;PerlPassEnv $key $val&quot;);
</pre>
<p>These are somewhat simple examples, but they should give you the basic idea. You can mix in any Perl code you desire. See <i>eg/httpd.conf.pl</i> and <i>eg/perl_sections.txt</i> in the mod_perl distribution for more examples.</p>
<p>Assume that you have a cluster of machines with similar configurations and only small distinctions between them: ideally you would want to maintain a single configuration file, but because the configurations aren't <i>exactly</i> the same (e.g. the &quot;ServerName&quot; directive) it's not quite that simple.</p>
<p>&quot;&lt;Perl&gt;&quot; sections come to rescue. Now you have a single configuration file and the full power of Perl to tweak the local configuration. For example to solve the problem of the &quot;ServerName&quot; directive you might have this &quot;&lt;Perl&gt;&quot; section:</p>

<pre>  &lt;Perl&gt;
  $ServerName = `hostname`;
  &lt;/Perl&gt;
</pre>
<p>For example if you want to allow personal directories on all machines except the ones whose names start with <i>secure</i>:</p>

<pre>  &lt;Perl&gt;
  $ServerName = `hostname`;
  if ($ServerName !~ /^secure/) {
      $UserDir = &quot;public.html&quot;;
  }
  else {
      $UserDir = &quot;DISABLED&quot;;
  }
  &lt;/Perl&gt;
</pre> <h2>API</h2>
<p>&quot;Apache2::PerlSections&quot; provides the following functions and/or methods:</p> <h3>&quot;server&quot;</h3>
<p>Get the current server's object for the &lt;Perl&gt; section</p>

<pre>  &lt;Perl&gt;
    $s = Apache2::PerlSections-&gt;server();
  &lt;/Perl&gt;
</pre>
<dl> 
<dt>obj: &quot;Apache2::PerlSections&quot; (class name)</dt> 
 
<dt>ret: $s ( &quot;Apache2::ServerRec object&quot; )</dt> 
 
<dt>since: 2.0.03</dt> 

</dl> <h2>@PerlConfig and $PerlConfig</h2>
<p>This array and scalar can be used to introduce literal configuration into the apache configuration. For example:</p>

<pre>  push @PerlConfig, 'Alias /foo /bar';
</pre>
<p>Or: <br/> $PerlConfig .= &quot;Alias /foo /bar\n&quot;;</p>
<p>See also &quot;$r-&gt;add_config&quot;</p> <h2>Configuration Variables</h2>
<p>There are a few variables that can be set to change the default behaviour of &quot;&lt;Perl&gt;&quot; sections.</p> <h3>$Apache2::PerlSections::Save</h3>
<p>Each &quot;&lt;Perl&gt;&quot; section is evaluated in its unique namespace, by default residing in a sub-namespace of &quot;Apache2::ReadConfig::&quot;, therefore any local variables will end up in that namespace. For example if a &quot;&lt;Perl&gt;&quot; section happened to be in file <i>/tmp/httpd.conf</i> starting on line 20, the namespace: &quot;Apache2::ReadConfig::tmp::httpd_conf::line_20&quot; will be used. Now if it had:</p>

<pre>  &lt;Perl&gt;
    $foo     = 5;
    my $bar  = 6;
    $My::tar = 7;
  &lt;/Perl&gt;
</pre>
<p>The local global variable $foo becomes $Apache2::ReadConfig::tmp::httpd_conf::line_20::foo, the other variable remain where they are.</p>
<p>By default, the namespace in which &quot;&lt;Perl&gt;&quot; sections are evaluated is cleared after each block closes. In our example nuking $Apache2::ReadConfig::tmp::httpd_conf::line_20::foo, leaving the rest untouched.</p>
<p>By setting $Apache2::PerlSections::Save to a true value, the content of those namespaces will be preserved and will be available for inspection by &quot;Apache2::Status&quot; and &quot;Apache2::PerlSections-&gt;dump&quot; In our example $Apache2::ReadConfig::tmp::httpd_conf::line_20::foo will still be accessible from other perl code, after the &quot;&lt;Perl&gt;&quot; section was parsed.</p> <h2>PerlSections Dumping</h2> <h3>&quot;Apache2::PerlSections-&gt;dump&quot;</h3>
<p>This method will dump out all the configuration variables mod_perl will be feeding to the apache config gears. The output is suitable to read back in via &quot;eval&quot;.</p>

<pre>  my $dump = Apache2::PerlSections-&gt;dump;
</pre>
<dl> 
<dt>ret: $dump ( string / &quot;undef&quot; )</dt> 
<dd>A string dump of all the Perl code encountered in &lt;Perl&gt; blocks, suitable to be read back via &quot;eval&quot;</dd>
</dl>
<p>For example:</p>

<pre>  &lt;Perl&gt;
  
  $Apache2::PerlSections::Save = 1;
  
  $Listen = 8529;
  
  $Location{&quot;/perl&quot;} = {
     SetHandler =&gt; &quot;perl-script&quot;,
     PerlHandler =&gt; &quot;ModPerl::Registry&quot;,
     Options =&gt; &quot;ExecCGI&quot;,
  };
  
  @DirectoryIndex = qw(index.htm index.html);
  
  $VirtualHost{&quot;www.foo.com&quot;} = {
     DocumentRoot =&gt; &quot;/tmp/docs&quot;,
     ErrorLog =&gt; &quot;/dev/null&quot;,
     Location =&gt; {
       &quot;/&quot; =&gt; {
         Allowoverride =&gt; 'All',
         Order =&gt; 'deny,allow',
         Deny  =&gt; 'from all',
         Allow =&gt; 'from foo.com',
       },
     },
  };
  &lt;/Perl&gt;
  
  &lt;Perl&gt;
  print Apache2::PerlSections-&gt;dump;
  &lt;/Perl&gt;
</pre>
<p>This will print something like this:</p>

<pre>  $Listen = 8529;
  
  @DirectoryIndex = (
    'index.htm',
    'index.html'
  );
  
  $Location{'/perl'} = (
      PerlHandler =&gt; 'Apache2::Registry',
      SetHandler =&gt; 'perl-script',
      Options =&gt; 'ExecCGI'
  );
  
  $VirtualHost{'www.foo.com'} = (
      Location =&gt; {
        '/' =&gt; {
          Deny =&gt; 'from all',
          Order =&gt; 'deny,allow',
          Allow =&gt; 'from foo.com',
          Allowoverride =&gt; 'All'
        }
      },
      DocumentRoot =&gt; '/tmp/docs',
      ErrorLog =&gt; '/dev/null'
  );
  
  1;
  __END__
</pre>
<p>It is important to put the call to &quot;dump&quot; in it's own &quot;&lt;Perl&gt;&quot; section, otherwise the content of the current &quot;&lt;Perl&gt;&quot; section will not be dumped.</p> <h3>&quot;Apache2::PerlSections-&gt;store&quot;</h3>
<p>This method will call the &quot;dump&quot; method, writing the output to a file, suitable to be pulled in via &quot;require&quot; or &quot;do&quot;.</p>

<pre>  Apache2::PerlSections-&gt;store($filename);
</pre>
<dl> 
<dt>arg1: $filename (string)</dt> 
<dd>The filename to save the dump output to</dd> 
<dt>ret: no return value</dt> 

</dl> <h2>Advanced API</h2>
<p>mod_perl 2.0 now introduces the same general concept of handlers to &quot;&lt;Perl&gt;&quot; sections. Apache2::PerlSections simply being the default handler for them.</p>
<p>To specify a different handler for a given perl section, an extra handler argument must be given to the section:</p>

<pre>  &lt;Perl handler=&quot;My::PerlSection::Handler&quot; somearg=&quot;test1&quot;&gt;
    $foo = 1;
    $bar = 2;
  &lt;/Perl&gt;
</pre>
<p>And in My/PerlSection/Handler.pm:</p>

<pre>  sub My::Handler::handler : handler {
      my ($self, $parms, $args) = @_;
      #do your thing!
  }
</pre>
<p>So, when that given &quot;&lt;Perl&gt;&quot; block in encountered, the code within will first be evaluated, then the handler routine will be invoked with 3 arguments:</p>
<dl> 
<dt>arg1: $self</dt> 
<dd>self-explanatory</dd> 
<dt>arg2: $parms ( &quot;Apache2::CmdParms&quot; )</dt> 
<dd>$parms is specific for the current Container, for example, you might want to call &quot;$parms-&gt;server()&quot; to get the current server.</dd> 
<dt>arg3: $args ( &quot;APR::Table object&quot;)</dt> 
<dd>the table object of the section arguments. The 2 guaranteed ones will be:  <pre>  $args-&gt;{'handler'} = 'My::PerlSection::Handler';
  $args-&gt;{'package'} = 'Apache2::ReadConfig';
    </pre> <p>Other &quot;name=&quot;value&quot;&quot; pairs given on the &quot;&lt;Perl&gt;&quot; line will also be included.</p> </dd>
</dl>
<p>At this point, it's up to the handler routing to inspect the namespace of the $args-&gt;{'package'} and chooses what to do.</p>
<p>The most likely thing to do is to feed configuration data back into apache. To do that, use Apache2::Server-&gt;add_config(&quot;directive&quot;), for example:</p>

<pre>  $parms-&gt;server-&gt;add_config(&quot;Alias /foo /bar&quot;);
</pre>
<p>Would create a new alias. The source code of &quot;Apache2::PerlSections&quot; is a good place to look for a practical example.</p> <h2>Verifying &quot;&lt;Perl&gt;&quot; Sections</h2>
<p>If the &quot;&lt;Perl&gt;&quot; sections include no code requiring a running mod_perl, it is possible to check those from the command line. But the following trick should be used:</p>

<pre>  # file: httpd.conf
  &lt;Perl&gt;
  #!perl
  
  # ... code here ...
  
  __END__
  &lt;/Perl&gt;
</pre>
<p>Now you can run:</p>

<pre>  % perl -c httpd.conf
</pre> <h2>Bugs</h2> <h3>&lt;Perl&gt; directive missing closing '&gt;'</h3>
<p>httpd-2.0.47 had a bug in the configuration parser which caused the startup failure with the following error:</p>

<pre>  Starting httpd:
  Syntax error on line ... of /etc/httpd/conf/httpd.conf:
  &lt;Perl&gt; directive missing closing '&gt;'     [FAILED]
</pre>
<p>This has been fixed in httpd-2.0.48. If you can't upgrade to this or a higher version, please add a space before the closing '&gt;' of the opening tag as a workaround. So if you had:</p>

<pre>  &lt;Perl&gt;
  # some code
  &lt;/Perl&gt;
</pre>
<p>change it to be:</p>

<pre>  &lt;Perl &gt;
  # some code
  &lt;/Perl&gt;
</pre> <h3>&lt;Perl&gt;[...]&gt; was not closed.</h3>
<p>On encountering a one-line &lt;Perl&gt; block, httpd's configuration parser will cause a startup failure with an error similar to this one:</p>

<pre>  Starting httpd:
  Syntax error on line ... of /etc/httpd/conf/httpd.conf:
  &lt;Perl&gt;use&gt; was not closed.
</pre>
<p>If you have written a simple one-line &lt;Perl&gt; section like this one :</p>

<pre>  &lt;Perl&gt;use Apache::DBI;&lt;/Perl&gt;
</pre>
<p>change it to be:</p>

<pre>   &lt;Perl&gt;
   use Apache::DBI;
   &lt;/Perl&gt;
</pre>
<p>This is caused by a limitation of httpd's configuration parser and is not likely to be changed to allow one-line block like the example above. Use multi-line blocks instead.</p> <h2>See Also</h2>
<p>mod_perl 2.0 documentation.</p> <h2>Copyright</h2>
<p>mod_perl 2.0 and its core modules are copyrighted under The Apache Software License, Version 2.0.</p> <h2>Authors</h2>
<p>The mod_perl development team and numerous contributors.</p>
