---
title: "ModPerl::RegistryLoader(3)"
name: "modperl-registryloader"
section: "3"
letter: "m"
url: "/docs/linux/man/3-modperl-registryloader/"
description: "ModPerl::RegistryLoader – Compile ModPerl::RegistryCooker scripts at server startup"
---

<p>ModPerl::RegistryLoader – Compile ModPerl::RegistryCooker scripts at server startup</p> <h2>Synopsis</h2>
<pre><code>  # in startup.pl
  use ModPerl::RegistryLoader ();
  use File::Spec ();
  
  # explicit uri =&gt; filename mapping
  my $rlbb = ModPerl::RegistryLoader-&gt;new(
      package =&gt; 'ModPerl::RegistryBB',
      debug   =&gt; 1, # default 0
  );
  $rlbb-&gt;handler($uri, $filename);
  
  ###
  # uri =&gt; filename mapping using a helper function
  sub trans {
      my $uri = shift;
      $uri =~ s|^/registry/|cgi-bin/|;
      return File::Spec-&gt;catfile(Apache2::ServerUtil::server_root, $uri);
  }
  my $rl = ModPerl::RegistryLoader-&gt;new(
      package =&gt; 'ModPerl::Registry',
      trans   =&gt; \&amp;trans,
  );
  $rl-&gt;handler($uri);
  
  ###
  $rlbb-&gt;handler($uri, $filename, $virtual_hostname);</code></pre><h2>Description</h2>
<p>This modules allows compilation of scripts, running under packages derived from &quot;ModPerl::RegistryCooker&quot;, at server startup. The script's handler routine is compiled by the parent server, of which children get a copy and thus saves some memory by initially sharing the compiled copy with the parent and saving the overhead of script's compilation on the first request in every httpd instance.</p>
<p>This module is of course useless for those running the &quot;ModPerl::PerlRun&quot; handler, because the scripts get recompiled on each request under this handler.</p> <h2>Methods</h2>
<dl> 
<dt><b>new()</b></dt> 
<dd>When creating a new &quot;ModPerl::RegistryLoader&quot; object, one has to specify which of the &quot;ModPerl::RegistryCooker&quot; derived modules to use. For example if a script is going to run under &quot;ModPerl::RegistryBB&quot; the object is initialized as:  <pre>  my $rlbb = ModPerl::RegistryLoader-&gt;new(
      package =&gt; 'ModPerl::RegistryBB',
  );
    </pre> <p>If the package is not specified &quot;ModPerl::Registry&quot; is assumed:</p>  <pre>  my $rlbb = ModPerl::RegistryLoader-&gt;new();
    </pre> <p>To turn the debugging on, set the <i>debug</i> attribute to a true value:</p>  <pre>  my $rlbb = ModPerl::RegistryLoader-&gt;new(
      package =&gt; 'ModPerl::RegistryBB',
      debug   =&gt; 1,
  );
    </pre> <p>Instead of specifying explicitly a filename for each uri passed to <b>handler()</b>, a special attribute <i>trans</i> can be set to a subroutine to perform automatic remapping.</p>  <pre>  my $rlbb = ModPerl::RegistryLoader-&gt;new(
      package =&gt; 'ModPerl::RegistryBB',
      trans   =&gt; \&amp;trans,
  );
    </pre> <p>See the <b>handler()</b> item for an example of using the <i>trans</i> attribute.</p> </dd> 
<dt><b>handler()</b></dt> 
<dd> <pre>  $rl-&gt;handler($uri, [$filename, [$virtual_hostname]]);
    </pre> <p>The <b>handler()</b> method takes argument of &quot;uri&quot; and optionally of &quot;filename&quot; and of &quot;virtual_hostname&quot;.</p> <p>URI to filename translation normally doesn't happen until HTTP request time, so we're forced to roll our own translation. If the filename is supplied it's used in translation.</p> <p>If the filename is omitted and a &quot;trans&quot; subroutine was not set in <b>new()</b>, the loader will try using the &quot;uri&quot; relative to the &quot;ServerRoot&quot; configuration directive. For example:</p>  <pre>  httpd.conf:
  -----------
  ServerRoot /usr/local/apache
  Alias /registry/ /usr/local/apache/cgi-bin/
  startup.pl:
  -----------
  use ModPerl::RegistryLoader ();
  my $rl = ModPerl::RegistryLoader-&gt;new(
      package =&gt; 'ModPerl::Registry',
  );
  # preload /usr/local/apache/cgi-bin/test.pl
  $rl-&gt;handler(/registry/test.pl);
    </pre> <p>To make the loader smarter about the URI-&gt;filename translation, you may provide the new() method with a trans() function to translate the uri to filename.</p> <p>The following example will pre-load all files ending with <i>.pl</i> in the <i>cgi-bin</i> directory relative to &quot;ServerRoot&quot;.</p>  <pre>  httpd.conf:
  -----------
  ServerRoot /usr/local/apache
  Alias /registry/ /usr/local/apache/cgi-bin/
  startup.pl:
  -----------
  {
      # test the scripts pre-loading by using trans sub
      use ModPerl::RegistryLoader ();
      use File::Spec ();
      use DirHandle ();
      use strict;
  
      my $dir = File::Spec-&gt;catdir(Apache2::ServerUtil::server_root,
                                  &quot;cgi-bin&quot;);
  
      sub trans {
          my $uri = shift; 
          $uri =~ s|^/registry/|cgi-bin/|;
          return File::Spec-&gt;catfile(Apache2::ServerUtil::server_root,
                                     $uri);
      }
  
      my $rl = ModPerl::RegistryLoader-&gt;new(
          package =&gt; &quot;ModPerl::Registry&quot;,
          trans   =&gt; \&amp;trans,
      );
      my $dh = DirHandle-&gt;new($dir) or die $!;
  
      for my $file ($dh-&gt;read) {
          next unless $file =~ /\.pl$/;
          $rl-&gt;handler(&quot;/registry/$file&quot;);
      }
  }
    </pre> <p>If $virtual_hostname argument is passed it'll be used in the creation of the package name the script will be compiled into for those registry handlers that use <b><i>namespace_from_uri()</i></b><i></i> method. See also the notes on $ModPerl::RegistryCooker::NameWithVirtualHost in the &quot;ModPerl::RegistryCooker&quot; documentation.</p> <p>Also explained in the &quot;ModPerl::RegistryLoader&quot; documentation, this only has an effect at run time if $ModPerl::RegistryCooker::NameWithVirtualHost is set to true, otherwise the $virtual_hostname argument is ignored.</p> </dd>
</dl> <h2>Implementation Notes</h2>
<p>&quot;ModPerl::RegistryLoader&quot; performs a very simple job, at run time it loads and sub-classes the module passed via the <i>package</i> attribute and overrides some of its functions, to emulate the run-time environment. This allows one to preload the same script into different registry environments.</p> <h2>Authors</h2>
<p>The original &quot;Apache2::RegistryLoader&quot; implemented by Doug MacEachern.</p>
<p>Stas Bekman did the porting to the new registry framework based on &quot;ModPerl::RegistryLoader&quot;.</p> <h2>SEE ALSO</h2>
<p>&quot;ModPerl::RegistryCooker&quot;, &quot;ModPerl::Registry&quot;, &quot;ModPerl::RegistryBB&quot;, &quot;ModPerl::PerlRun&quot;, <b>Apache</b>(3), <b>mod_perl</b>(3)</p>
