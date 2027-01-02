---
title: "File::UserConfig(3)"
name: "file-userconfig"
section: "3"
letter: "f"
url: "/docs/linux/man/3-file-userconfig/"
description: "File::UserConfig – Get a user's existing config directory, or copy in defaults"
---

<p>File::UserConfig – Get a user's existing config directory, or copy in defaults</p>

<pre>  # The most simple Do What I Mean usage.
  $configdir = File::UserConfig-&gt;configdir;
  
  # Or without taking advantage of convention-based defaults
  $configdir = File::UserConfig-&gt;new(
        dist     =&gt; 'My-Application',
        module   =&gt; 'My::Application',
        dirname  =&gt; '.myapp',
        sharedir =&gt; $defaults_here,
        )-&gt;configdir;
</pre> <h2>DESCRIPTION</h2>
<p>Many modules or applications maintain a user-spec configuration data directory. And the implementation pattern is generally the same.</p>
<p>A directory like <i>/home/myuser/.application</i> is created and populating by a set of default files the first time an application runs, and from there on, the files in that directory are modified.</p>
<p>&quot;File::UserConfig&quot; provides standard, light and sub-classable default implementation of this concept that Does The Right Thing with the directory names.</p> <h3>Applying Perl Conventions</h3>
<p>&quot;File::UserConfig&quot; applies and automates the following conventions.</p>
<p><b>1. We are using the distribution name?</b></p>
<p>The use of &quot;File::ShareDir&quot; is based on distribution name (more on that later) so we need to know it.</p>
<p>The CPAN convention is for a dist to be named &quot;Foo-Bar&quot; after the main module &quot;Foo::Bar&quot; in the distribution, but sometimes this varies, and sometimes you will want to call &quot;File::UserConfig&quot; from other than the main module. But unless you say otherwise, &quot;File::UserConfig&quot; will assume that if you call it from &quot;Module::Name&quot;, that is probably the main module, and thus your dist is probably called &quot;Module-Name&quot;.</p>
<p><b>2. What config directory name is used</b></p>
<p>On platforms which keep application-specific data in its own directory, well away from the data the user actually create themself, we just use the dist name.</p>
<p>On Unix, which has a combined home directory, we remap the dist name to be a lowercase hidden name with all '-' chars as '_'.</p>
<p>So on unix only, &quot;Module::Name&quot; will become &quot;.module_name&quot;. Most of the time, this will end up what you would have used anyway.</p>
<p><b>3. Where does the config directory live</b></p>
<p>&quot;File::UserConfig&quot; knows where your home directory is by using File::HomeDir. And more specifically, on platforms that support application data being kept in a subdirectory, it will use that as well.</p>
<p>On Unix, Windows, and Mac OS X, it will just Do The Right Thing.</p>
<p><b>4. Where do the defaults come from?</b></p>
<p>The ability for a distribution to provide a directory full of default files is provided in Perl by File::ShareDir.</p>
<p>Of course, we're also assuming you are using Module::Install so you have access to its &quot;install_share&quot; command, and that the only thing your dist is going to install to it will be the default config dir.</p> <h2>METHODS</h2>
<p>The 6 accessors all feature implicit constructors.</p>
<p>In other words, the two following lines are equivalent.</p>

<pre>  # Explicitly
  $configdir = File::UserConfig-&gt;new( ... )-&gt;configdir;
  
  # Auto-construction
  $configdir = File::UserConfig-&gt;configdir( ... );
  
  # Thus, using all default params we can just
  $configdir = File::UserConfig-&gt;configdir;
</pre> <h3>new</h3>
<pre>  my $config = File::UserConfig-&gt;new(
      dist      =&gt; 'Not-This-Class',
      dirname   =&gt; '.myconfig',
      sharedir  =&gt; 'defaultconfig',
      homedir   =&gt; $username,
      );
</pre>
<p>The &quot;new&quot; constructor takes a set of optional named params, and finds the user's configuration directory, creating it by copying in a default directory if an existing one cannot be found.</p>
<p>In almost every case, you will want to use all the defaults and let everything be determined automatically for you. The sample above tries to show some of the limited number of situations in which you might want to consider providing your own values.</p>
<p>But most times, you don't want to or need to. Try it without params first, and add some params if it isn't working for you.</p>
<p>If you want to do some custom actions after you copy in the directory, the subclass and add it after you call the parent &quot;new&quot; method.</p>
<p>Returns a new &quot;File::UserConfig&quot; object, or dies on error.</p> <h3>dist</h3>
<pre>  $name = File::UserConfig-&gt;new(...)-&gt;dist;
  
  $name = File::UserConfig-&gt;dist(...);
</pre>
<p>The &quot;dist&quot; accessor returns the name of the distribution.</p> <h3>module</h3>
<pre>  $name = File::UserConfig-&gt;new(...)-&gt;module;
  
  $name = File::UserConfig-&gt;module(...);
</pre>
<p>The &quot;module&quot; accessor returns the name of the module.</p>
<p>Although the default dirname is based off the dist name, the module name is the one used to find the shared dir.</p> <h3>dirname</h3>
<pre>  $dir = File::UserConfig-&gt;new(...)-&gt;dirname;
  
  $dir = File::UserConfig-&gt;dirname(...);
</pre>
<p>The &quot;dirname&quot; accessor returns the name to be used for the config directory name, below the homedir. For example '.foo_bar'.</p> <h3>sharedir</h3>
<pre>  $dir = File::UserConfig-&gt;new(...)-&gt;sharedir;
  
  $dist = File::UserConfig-&gt;sharedir(...);
</pre>
<p>The &quot;sharedir&quot; accessor returns the name of the directory where the shared default configuration is held.</p>
<p>Returns a path string, verified to exist before being returned.</p> <h3>homedir</h3>
<pre>  $dir = File::UserConfig-&gt;new(...)-&gt;homedir;
  
  $dist = File::UserConfig-&gt;homedir(...);
</pre>
<p>The &quot;homedir&quot; accessor returns the location of the home direcotry, that the config dir will be created or found below.</p>
<p>Returns a path string, verified to exist before being returned.</p> <h3>configdir</h3>
<pre>  $dir = File::UserConfig-&gt;new(...)-&gt;configdir;
  
  $dist = File::UserConfig-&gt;configdir(...);
</pre>
<p>The &quot;sharedir&quot; accessor returns the name of the directory where the shared default configuration is held.</p>
<p>Returns a path string, verified to exist before being returned.</p> <h2>SUPPORT</h2>
<p>Bugs should always be submitted via the CPAN bug tracker</p>
<p>&lt;http://rt.cpan.org/NoAuth/ReportBug.html?Queue=File-UserConfig&gt;</p>
<p>For other issues, contact the maintainer</p> <h2>AUTHOR</h2>
<p>Adam Kennedy &lt;adamk@cpan.org&gt;</p> <h2>SEE ALSO</h2>
<p>File::HomeDir, File::ShareDir</p> <h2>COPYRIGHT</h2>
<p>Copyright 2006 - 2008 Adam Kennedy.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
<p>The full text of the license can be found in the LICENSE file included with this module.</p>
