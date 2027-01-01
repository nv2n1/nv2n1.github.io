---
title: "YAML::PP::Schema::Binary(3)"
name: "yaml-pp-schema-binary"
section: "3"
letter: "y"
url: "/docs/linux/man/3-yaml-pp-schema-binary/"
description: "YAML::PP::Schema::Binary – Schema for loading and binary data"
---

<p>YAML::PP::Schema::Binary – Schema for loading and binary data</p> <h2>SYNOPSIS</h2>
<pre><code>    use YAML::PP;
    my $yp = YAML::PP-&gt;new( schema =&gt; [qw/ + Binary /] );
    # or
    my ($binary, $same_binary) = $yp-&gt;load_string(&lt;&lt;'EOM');
    --- !!binary "\
      R0lGODlhDAAMAIQAAP//9/X17unp5WZmZgAAAOfn515eXvPz7Y6OjuDg4J+fn5\
      OTk6enp56enmlpaWNjY6Ojo4SEhP/++f/++f/++f/++f/++f/++f/++f/++f/+\
      +f/++f/++f/++f/++f/++SH+Dk1hZGUgd2l0aCBHSU1QACwAAAAADAAMAAAFLC\
      AgjoEwnuNAFOhpEMTRiggcz4BNJHrv/zCFcLiwMWYNG84BwwEeECcgggoBADs="
    --- !!binary |
      R0lGODlhDAAMAIQAAP//9/X17unp5WZmZgAAAOfn515eXvPz7Y6OjuDg4J+fn5
      OTk6enp56enmlpaWNjY6Ojo4SEhP/++f/++f/++f/++f/++f/++f/++f/++f/+
      +f/++f/++f/++f/++f/++SH+Dk1hZGUgd2l0aCBHSU1QACwAAAAADAAMAAAFLC
      AgjoEwnuNAFOhpEMTRiggcz4BNJHrv/zCFcLiwMWYNG84BwwEeECcgggoBADs=
    # The binary value above is a tiny arrow encoded as a gif image.
    EOM</code></pre><h2>DESCRIPTION</h2>
<p>See &lt;https://yaml.org/type/binary.html&gt;</p>
<p>By prepending a base64 encoded binary string with the &quot;!!binary&quot; tag, it can be automatically decoded when loading.</p>
<p>Note that the logic for dumping is probably broken, see &lt;https://github.com/perlpunk/YAML-PP-p5/issues/28&gt;.</p>
<p>Suggestions welcome.</p> <h2>METHODS</h2>
<dl> 
<dt>register</dt> 
<dd>Called by YAML::PP::Schema</dd>
</dl>
