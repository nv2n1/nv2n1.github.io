---
title: "MooX::ConfigFromFile::Role::HashMergeLoaded(3)"
name: "moox-configfromfile-role-hashmergeloaded"
section: "3"
letter: "m"
url: "/docs/linux/man/3-moox-configfromfile-role-hashmergeloaded/"
description: "MooX::ConfigFromFile::Role::HashMergeLoaded – allows better merge strategies for multiple config files"
---

<p>MooX::ConfigFromFile::Role::HashMergeLoaded – allows better merge strategies for multiple config files</p> <h2>SYNOPSIS</h2>
<pre><code>  package MyApp::Cmd::TPau;
  use DBI;
  use Moo;
  use MooX::Cmd with_configfromfile =&gt; 1;
  
  with "MooX::ConfigFromFile::Role::HashMergeLoaded";
  has csv =&gt; (is =&gt; "ro", required =&gt; 1);
  sub execute
  {
      my $self = shift;
      DBI-&gt;connect("DBI::csv:", undef, undef, $self-&gt;csv);
  }
  __END__
  $ cat etc/myapp.json
  {
    "csv": {
      "f_ext": ".csv/r",
      "csv_sep_char": ";",
      "csv_class": "Text::CSV_XS"
    }
  }
  $cat etc/myapp-tpau.json
  {
    "csv": {
      "f_dir": "data/tpau"
    }
  }</code></pre><h2>DESCRIPTION</h2>
<p>This is an additional role for MooX::ConfigFromFile to allow better merging of deep structures.</p> <h2>ATTRIBUTES</h2> <h3>config_merge_behavior</h3>
<p>This attribute contains the behavior which will config_merger use to merge particular loaded configurations.</p> <h3>config_merger</h3>
<p>This attribute contains the instance of Hash::Merge used to merge the <i>raw_loaded_config</i> into <i>loaded_config</i>.</p> <h3>loaded_config</h3>
<p>This role modifies the builder for <i>loaded_config</i> by merging the items from <i>raw_loaded_config</i> in order of appearance. It is assumed that more relevant config files are in front and are filled up with defaults in following ones.</p> <h2>AUTHOR</h2>
<p>Jens Rehsack, &quot;&lt;rehsack at cpan.org&gt;&quot;</p>  <h2>LICENSE AND COPYRIGHT</h2>
<p>Copyright 2015-2018 Jens Rehsack.</p>
<p>This program is free software; you can redistribute it and/or modify it under the terms of either: the GNU General Public License as published by the Free Software Foundation; or the Artistic License.</p>
<p>See &lt;http://dev.perl.org/licenses/&gt; for more information.</p>
