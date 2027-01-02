---
title: "Config::MVP(3)"
name: "config-mvp"
section: "3"
letter: "c"
url: "/docs/linux/man/3-config-mvp/"
description: "Config::MVP – multivalue-property package-oriented configuration"
---

<p>Config::MVP – multivalue-property package-oriented configuration</p> <h2>VERSION</h2>
<p>version 2.200013</p> <h2>SYNOPSIS</h2>
<p>If you want a useful synopsis, consider this code which actually comes from Config::MVP::Assembler:</p><pre><code>  my $assembler = Config::MVP::Assembler-&gt;new;
  # Maybe you want a starting section:
  my $section = $assembler-&gt;section_class-&gt;new({ name =&gt; '_' });
  $assembler-&gt;sequence-&gt;add_section($section);
  # We'll add some values, which will go to the starting section:
  $assembler-&gt;add_value(x =&gt; 10);
  $assembler-&gt;add_value(y =&gt; 20);
  # Change to a new section...
  $assembler-&gt;change_section($moniker);
  # ...and add values to that section.
  $assembler-&gt;add_value(x =&gt; 100);
  $assembler-&gt;add_value(y =&gt; 200);</code></pre><p>This doesn't make sense? Well, read on.</p><pre><code>(You can also read the 2009 RJBS Advent Calendar article &lt;http://advent.rjbs.manxome.org/2009/2009-12-20.html&gt; on Config::MVP!)</code></pre><h2>DESCRIPTION</h2>
<p>MVP is a mechanism for loading configuration (or other information) for libraries. It doesn't read a file or a database. It's a helper for things that do.</p>
<p>The idea is that you end up with a Config::MVP::Sequence object, and that you can use that object to fully configure your library or application. The sequence will contain a bunch of Config::MVP::Section objects, each of which is meant to provide configuration for a part of your program. Most of these sections will be directly related to a Perl library that you'll use as a plugin or helper. Each section will have a name, and every name in the sequence will be unique.</p>
<p>This is a pretty abstract set of behaviors, so we'll provide some more concrete examples that should help explain how things work.</p> <h2>PERL VERSION</h2>
<p>This module should work on any version of perl still receiving updates from the Perl 5 Porters. This means it should work on any version of perl released in the last two to three years. (That is, if the most recently released version is v5.40, then this module should work on both v5.40 and v5.38.)</p>
<p>Although it may work on older versions of perl, no guarantee is made that the minimum required version will not be increased. The version may be increased for any reason, and there is no promise that patches will be accepted to lower the minimum required perl.</p> <h2>EXAMPLE</h2>
<p>Imagine that we've got a program called DeliveryBoy that accepts mail and does stuff with it. The &quot;stuff&quot; is entirely up to the user's configuration. He can set up plugins that will be used on the message. He writes a config file that's read by Config::MVP::Reader::INI, which is a thin wrapper around Config::MVP used to load MVP-style config from <i>INI</i> files.</p>
<p>Here's the user's configuration:</p>

<pre>  [Whitelist]
  require_pgp = 1
  file = whitelist-family
  file = whitelist-friends
  file = whitelist-work
  [SpamFilter]
  filterset = standard
  max_score = 5
  action    = bounce
  [SpamFilter / SpamFilter_2]
  filterset = aggressive
  max_score = 5
  action    = tag
  [VerifyPGP]
  [Deliver]
  dest = Maildir
</pre>
<p>The user will end up with a sequence with five sections, which we can represent something like this:</p>

<pre>  { name    =&gt; 'Whitelist',
    package =&gt; 'DeliveryBoy::Plugin::Whitelist',
    payload =&gt; {
      require_pgp =&gt; 1,
      files   =&gt; [ qw(whitelist-family whitelist-friends whitelist-work) ]
    },
  },
  { name    =&gt; 'SpamFilter',
    package =&gt; 'DeliveryBoy::Plugin::SpamFilter',
    payload =&gt; {
      filterset =&gt; 'standard',
      max_score =&gt; 5,
      action    =&gt; 'bounce',
    }
  },
  { name    =&gt; 'SpamFilter_2',
    package =&gt; 'DeliveryBoy::Plugin::SpamFilter',
    payload =&gt; {
      filterset =&gt; 'aggressive',
      max_score =&gt; 5,
      action    =&gt; 'tag',
    },
  },
  { name    =&gt; 'VerifyPGP',
    package =&gt; 'DeliveryBoy::Plugin::VerifyPGP',
    payload =&gt; { },
  },
  { name    =&gt; 'Deliver',
    package =&gt; 'DeliveryBoy::Plugin::Deliver',
    payload =&gt; { dest =&gt; 'Maildir' },
  },
</pre>
<p>The INI reader uses Config::MVP::Assembler to build up configuration section by section as it goes, so that's how we'll talk about what's going on.</p>
<p>Every section of the config file was converted into a section in the MVP sequence. Each section has a unique name, which defaults to the name of the INI section. Each section is also associated with a package, which was expanded from the INI section name. The way that names are expanded can be customized by subclassing the assembler.</p>
<p>Every section also has a payload -- a hashref of settings. Note that every entry in every payload is a simple scalar except for one. The &quot;files&quot; entry for the Whitelist section is an arrayref. Also, note that while it appears as &quot;files&quot; in the final output, it was given as &quot;file&quot; in the input.</p>
<p>Config::MVP provides a mechanism by which packages can define aliases for configuration names and an indication of what names correspond to &quot;multi-value parameters.&quot; (That's part of the meaning of the name &quot;MVP.&quot;) When the MVP assembler is told to start a section for &quot;Whitelist&quot; it expands the section name, loads the package, and inspects it for aliases and multivalue parameters. Then if multiple entries for a non-multivalue parameter are given, an exception can be raised. Multivalue parameters are always pushed onto arrayrefs and non-multivalue parameters are left as found.</p> <h3>...so what now?</h3>
<p>So, once our DeliveryBoy program has loaded its configuration, it needs to initialize its plugins. It can do something like the following:</p>

<pre>  my $sequence = $deliveryboy-&gt;load_config;
  for my $section ($sequence-&gt;sections) {
    my $plugin = $section-&gt;package-&gt;new( $section-&gt;payload );
    $deliveryboy-&gt;add_plugin( $section-&gt;name, $plugin );
  }
</pre>
<p>That's it! In fact, allowing this very, very block of code to load configuration and initialize plugins is the goal of Config::MVP.</p>
<p>The one thing not depicted is the notion of a &quot;root section&quot; that you might expect to see in an INI file. This can be easily handled by starting your assembler off with a pre-built section where root settings will end up. For more information on this, look at the docs for the specific components.</p> <h2>WHAT NEXT?</h2> <h3>Making Packages work with MVP</h3>
<p>Any package can be used as part of an MVP section. Packages can provide some methods to help MVP work with them. It isn't a problem if they are not defined</p>
<p><i>mvp_aliases</i></p>
<p>This method should return a hashref of name remappings. For example, if it returned this hashref:</p>

<pre>  {
    file =&gt; 'files',
    path =&gt; 'files',
  }
</pre>
<p>Then attempting to set either the &quot;file&quot; or &quot;path&quot; setting for the section would actually set the &quot;files&quot; setting.</p>
<p><i>mvp_multivalue_args</i></p>
<p>This method should return a list of setting names that may have multiple values and that will always be stored in an arrayref.</p> <h3>The Assembler</h3>
<p>Config::MVP::Assembler is a state machine that makes it easy to build up your MVP-style configuration by firing off a series of events: new section, new setting, etc. You might want to subclass it to change the class of sequence or section that's used or to change how section names are expanded into packages.</p> <h3>Sequences and Sections</h3>
<p>Config::MVP::Sequence and Config::MVP::Section are the two most important classes in MVP. They represent the overall configuration and each section of the configuration, respectively. They're both fairly simple classes, and you probably won't need to subclass them, but it's easy.</p> <h3>Examples in the World</h3>
<p>For examples of Config::MVP in use, you can look at Dist::Zilla or App::Addex.</p> <h2>AUTHOR</h2>
<p>Ricardo Signes &lt;cpan@semiotic.systems&gt;</p> <h2>CONTRIBUTORS</h2>
<ul> <li>Alexandr Ciornii &lt;alexchorny@gmail.com&gt;</li> <li>George Hartzell &lt;hartzell@alerce.com&gt;</li> <li>Karen Etheridge &lt;ether@cpan.org&gt;</li> <li>Kent Fredric &lt;kentfredric@gmail.com&gt;</li> <li>Philippe Bruhat (BooK) &lt;book@cpan.org&gt;</li> <li>Ricardo Signes &lt;rjbs@semiotic.systems&gt;</li> <li>Sven Kirmess &lt;sven.kirmess@kzone.ch&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2022 by Ricardo Signes.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
