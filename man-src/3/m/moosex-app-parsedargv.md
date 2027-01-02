---
title: "MooseX::App::ParsedArgv(3)"
name: "moosex-app-parsedargv"
section: "3"
letter: "m"
url: "/docs/linux/man/3-moosex-app-parsedargv/"
description: "MooseX::App::ParsedArgv – Parses @ARGV"
---

<p>MooseX::App::ParsedArgv – Parses @ARGV</p> <h2>SYNOPSIS</h2>
<pre><code> use MooseX::App::ParsedArgv;
 my $argv = MooseX::App::ParsedArgv-&gt;instance;
 
 foreach my $option ($argv-&gt;available('option')) {
     say "Parsed ".$option-&gt;key;
 }</code></pre><h2>DESCRIPTION</h2>
<p>This is a helper class that holds all options parsed from @ARGV. It is implemented as a singleton. Unless you are developing a MooseX::App plugin you usually do not need to interact with this class.</p> <h2>METHODS</h2> <h3>new</h3>
<p>Create a new MooseX::App::ParsedArgv instance. Needs to be called as soon as possible.</p> <h3>instance</h3>
<p>Get the current MooseX::App::ParsedArgv instance. If there is no instance a new one will be created.</p> <h3>argv</h3>
<p>Accessor for the initinal @ARGV.</p> <h3>hints</h3>
<p>ArrayRef of attributes that tells the parser which attributes should be regarded as flags without values.</p> <h3>first_argv</h3>
<p>Shifts the current first element from @ARGV.</p> <h3>available</h3>
<pre> my @options = $self-&gt;available($type);
 OR
 my @options = $self-&gt;available();
</pre>
<p>Returns an array of all parsed options or parameters that have not yet been consumed. The array elements will be MooseX::App::ParsedArgv::Element objects.</p> <h3>consume</h3>
<pre> my $option = $self-&gt;consume($type);
 OR
 my $option = $self-&gt;consume();
</pre>
<p>Returns the first option/parameter of the local @ARGV that has not yet been consumed as a MooseX::App::ParsedArgv::Element object.</p> <h3>elements</h3>
<p>Returns all parsed options and parameters.</p> <h3>extra</h3>
<p>Returns an array reference of unconsumed positional parameters and extra values.</p>
