---
title: "Tangram::Type::Dump::YAML(3)"
name: "tangram-type-dump-yaml"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tangram-type-dump-yaml/"
description: "Tangram::Type::Dump::YAML – serialise fields of an object via YAML to a column"
---

<p>Tangram::Type::Dump::YAML – serialise fields of an object via YAML to a column</p> <h2>SYNOPSIS</h2>
<pre><code>   use Tangram::Core;
   use Tangram::Type::Dump::YAML;
   $schema = Tangram::Schema-&gt;new(
      classes =&gt; { NaturalPerson =&gt; { fields =&gt; {
      yaml =&gt;
      {
         diary =&gt; # diary is a perl hash 
         {
            col =&gt; 'diarydata',
            sql =&gt; 'TEXT', # better be large enough!  :)
            # YAML dumper control, values here are defaults
            options =&gt; {
                Indent =&gt; 2,
                UseHeader =&gt; 1,
                UseVersion =&gt; 1,
                SortKeys =&gt; 1,
                UseCode =&gt; 0,
                # ... etc, see the YAML man page for more
            },
      }
      }}});</code></pre><h2>DESCRIPTION</h2>
<p>Tangram::Type::Dump::YAML is very much like Tangram::Type::Dump::Perl, only serialisation is achieved via YAML and not Data::Dumper.</p>
<p>This is currently untested, but is known to have bugs, largely to do with the fact that YAML can't serialise blessed references (see &lt;http://rt.cpan.org/NoAuth/Bug.html?id=4784&gt;).</p>
