---
title: "Pod::Readme::Types(3)"
name: "pod-readme-types"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pod-readme-types/"
description: "Pod::Readme::Types – Types used by Pod::Readme"
---

<p>Pod::Readme::Types – Types used by Pod::Readme</p> <h2>SYNOPSIS</h2>
<pre><code>  use Pod::Readme::Types qw/ Indentation /;
  has verbatim_indent =&gt; (
    is      =&gt; 'ro',
    isa     =&gt; Indentation,
    default =&gt; 2,
  );</code></pre><h2>DESCRIPTION</h2>
<p>This module provides types for use with the modules in Pod::Readme.</p>
<p>It is intended for internal use, although some of these may be useful for writing plugins (see Pod::Readme::Plugin).</p> <h2>EXPORTS</h2>
<p>None by default. All functions must be explicitly exported.</p> <h3>&quot;Indentation&quot;</h3>
<p>The indentation level used for verbatim text. Must be an integer greater than or equal to 2.</p> <h3>&quot;HeadingLevel&quot;</h3>
<p>A heading level, used for plugin headings.</p>
<p>Must be either 1, 2 or 3. (Note that &quot;=head4&quot; is not allowed, since some plugins use subheadings.)</p> <h3>&quot;TargetName&quot;</h3>
<p>A name of a target, e.g. &quot;readme&quot;.</p> <h3>&quot;Dir&quot;</h3>
<p>A directory. Can be a string or Path::Tiny object.</p> <h3>&quot;File&quot;</h3>
<p>A file. Can be a string or Path::Tiny object.</p> <h3>&quot;IO&quot;</h3>
<p>An IO::Handle or IO::String object.</p> <h3>&quot;ReadIO&quot;</h3> <h3>&quot;WriteIO&quot;</h3>
<p>&quot;IO&quot; types, which coerce filehandles to read/write &lt;IO:Handles&gt;, respectively.</p>
