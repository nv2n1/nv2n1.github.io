---
title: "Glib::OptionGroup(3)"
name: "glib-optiongroup"
section: "3"
letter: "g"
url: "/docs/linux/man/3-glib-optiongroup/"
description: "Glib::OptionGroup – group of options for command line option parsing"
---

<p>Glib::OptionGroup – group of options for command line option parsing</p> <h2>SYNOPSIS</h2>
<pre><code>  my ($verbose, $source, $filenames) = ('', undef, []);
  my $entries = [
    { long_name =&gt; 'verbose',
      short_name =&gt; 'v',
      arg_type =&gt; 'none',
      arg_value =&gt; \$verbose,
      description =&gt; 'be verbose' },
    { long_name =&gt; 'source',
      short_name =&gt; 's',
      arg_type =&gt; 'string',
      arg_value =&gt; \$source,
      description =&gt; 'set the source',
      arg_description =&gt; 'source' },
    [ 'filenames', 'f', 'filename-array', \$filenames ],
  ];
  my $context = Glib::OptionContext-&gt;new ('- urgsify your life');
  $context-&gt;add_main_entries ($entries, 'C');
  $context-&gt;parse ();
  # $verbose, $source, and $filenames are now updated according to the
  # command line options given</code></pre><h2>HIERARCHY</h2>
<pre>  Glib::Boxed
  +----Glib::OptionGroup
</pre> <h2>METHODS</h2> <h3>optioncontext = Glib::OptionContext-&gt;<b>new</b> ($parameter_string)</h3>
<dl> 
<dt>•</dt> 
<dd>$parameter_string (string)</dd>
</dl> <h3>optiongroup = Glib::OptionGroup-&gt;<b>new</b> (key =&gt; value, ...)</h3>
<p>Creates a new option group from the given key-value pairs. The valid keys are name, description, help_description, and entries. The first three specify strings while the last one, entries, specifies an array reference of option entries. Example:</p>

<pre>  my $group = Glib::OptionGroup-&gt;new (
                name =&gt; 'urgs',
                description =&gt; 'Urgs Urgs Urgs',
                help_description =&gt; 'Help with Urgs',
                entries =&gt; \@entries);
</pre>
<p>An option entry is a hash reference like this:</p>

<pre>  { long_name =&gt; 'verbose',
    short_name =&gt; 'v',
    flags =&gt; [qw/reverse hidden in-main/],
    arg_type =&gt; 'none',
    arg_value =&gt; \$verbose,
    description =&gt; 'verbose desc.',
    arg_description =&gt; 'verbose arg desc.' }
</pre>
<p>Of those keys only long_name, arg_type, and arg_value are required. So this is a valid option entry too:</p>

<pre>  { long_name =&gt; 'package-names',
    arg_type =&gt; 'string-array',
    arg_value =&gt; \$package_names }
</pre>
<p>For convenience, option entries can also be specified as array references containing long_name, short_name, arg_type, and arg_value:</p>

<pre>  [ 'filenames', 'f', 'filename-array', \$filenames ]
</pre>
<p>If you don't want an option to have a short name, specify undef for it:</p>

<pre>  [ 'filenames', undef, 'filename-array', \$filenames ]
</pre> <h3>$context-&gt;<b>add_group</b> ($group)</h3>
<dl> 
<dt>•</dt> 
<dd>$group (Glib::OptionGroup)</dd>
</dl> <h3>$context-&gt;<b>add_main_entries</b> ($entries, $translation_domain)</h3>
<ul> <li>$entries (scalar) reference to an array of option entries</li> <li>$translation_domain (string)</li>
</ul> <h3>boolean = $context-&gt;<b>get_help_enabled</b></h3> <h3>$context-&gt;<b>set_help_enabled</b> ($help_enabled)</h3>
<dl> 
<dt>•</dt> 
<dd>$help_enabled (boolean)</dd>
</dl> <h3>boolean = $context-&gt;<b>get_ignore_unknown_options</b></h3> <h3>$context-&gt;<b>set_ignore_unknown_options</b> ($ignore_unknown)</h3>
<dl> 
<dt>•</dt> 
<dd>$ignore_unknown (boolean)</dd>
</dl> <h3>optiongroup = $context-&gt;<b>get_main_group</b></h3> <h3>$context-&gt;<b>set_main_group</b> ($group)</h3>
<dl> 
<dt>•</dt> 
<dd>$group (Glib::OptionGroup)</dd>
</dl> <h3>boolean = $context-&gt;<b>parse</b></h3>
<p>This method works directly on <i>@ARGV</i><i></i>.</p>
<p>May croak with a Glib::Error in $@ on failure.</p> <h3>$group-&gt;<b>set_translate_func</b> ($func, $data=undef)</h3>
<ul> <li>$func (scalar)</li> <li>$data (scalar)</li>
</ul> <h3>$group-&gt;<b>set_translation_domain</b> ($domain)</h3>
<dl> 
<dt>•</dt> 
<dd>$domain (string)</dd>
</dl> <h2>ENUMS AND FLAGS</h2> <h3>enum Glib::OptionArg</h3>
<ul> <li>'none' / 'G_OPTION_ARG_NONE'</li> <li>'string' / 'G_OPTION_ARG_STRING'</li> <li>'int' / 'G_OPTION_ARG_INT'</li> <li>'callback' / 'G_OPTION_ARG_CALLBACK'</li> <li>'filename' / 'G_OPTION_ARG_FILENAME'</li> <li>'string-array' / 'G_OPTION_ARG_STRING_ARRAY'</li> <li>'filename-array' / 'G_OPTION_ARG_FILENAME_ARRAY'</li> <li>'double' / 'G_OPTION_ARG_DOUBLE'</li> <li>'int64' / 'G_OPTION_ARG_INT64'</li>
</ul> <h3>flags Glib::OptionFlags</h3>
<ul> <li>'none' / 'G_OPTION_FLAG_NONE'</li> <li>'hidden' / 'G_OPTION_FLAG_HIDDEN'</li> <li>'in-main' / 'G_OPTION_FLAG_IN_MAIN'</li> <li>'reverse' / 'G_OPTION_FLAG_REVERSE'</li> <li>'no-arg' / 'G_OPTION_FLAG_NO_ARG'</li> <li>'filename' / 'G_OPTION_FLAG_FILENAME'</li> <li>'optional-arg' / 'G_OPTION_FLAG_OPTIONAL_ARG'</li> <li>'noalias' / 'G_OPTION_FLAG_NOALIAS'</li>
</ul> <h2>SEE ALSO</h2>
<p>Glib, Glib::Boxed</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2003-2011 by the gtk2-perl team.</p>
<p>This software is licensed under the LGPL. See Glib for a full notice.</p>
