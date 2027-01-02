---
title: "SQL::Translator::Filter::DefaultExtra(3)"
name: "sql-translator-filter-defaultextra"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sql-translator-filter-defaultextra/"
description: "SQL::Translator::Filter::DefaultExtra – Set default extra data values for schema objects."
---

<p>SQL::Translator::Filter::DefaultExtra – Set default extra data values for schema objects.</p> <h2>SYNOPSIS</h2>
<pre><code>  use SQL::Translator;
  my $sqlt = SQL::Translator-&gt;new(
      from =&gt; 'MySQL',
      to   =&gt; 'MySQL',
      filters =&gt; [
        DefaultExtra =&gt; {
            # XXX - These should really be ordered
            # Default widget for fields to basic text edit.
            'field.widget' =&gt; 'text',
            # idea:
            'field(data_type=BIT).widget' =&gt; 'yesno',
            # Default label (human formated name) for fields and tables
            'field.label'  =&gt; '=ucfirst($name)',
            'table.label'  =&gt; '=ucfirst($name)',
        },
      ],
  ) || die "SQLFairy error : ".SQL::Translator-&gt;error;
  my $sql = $sqlt-&gt;translate || die "SQLFairy error : ".$sqlt-&gt;error;</code></pre><h2>DESCRIPTION</h2>
<p>Maybe I'm trying to do too much in one go. Args set a match and then an update, if you want to set lots of things, use lots of filters!</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-perl/">perl</a>(1), SQL::Translator</p>
