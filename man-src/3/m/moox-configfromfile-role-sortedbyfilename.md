---
title: "MooX::ConfigFromFile::Role::SortedByFilename(3)"
name: "moox-configfromfile-role-sortedbyfilename"
section: "3"
letter: "m"
url: "/docs/linux/man/3-moox-configfromfile-role-sortedbyfilename/"
description: "MooX::ConfigFromFile::Role::SortedByFilename – allows filename based sort algorithm for multiple config files"
---

<p>MooX::ConfigFromFile::Role::SortedByFilename – allows filename based sort algorithm for multiple config files</p> <h2>SYNOPSIS</h2>
<pre><code>  package MyApp::Cmd::TPau;
  use DBI;
  use Moo;
  use MooX::Cmd with_configfromfile =&gt; 1;
  
  with "MooX::ConfigFromFile::Role::SortedByFilename";
  with "MooX::ConfigFromFile::Role::HashMergeLoaded";
  # ensure hashes are merged by top-most scalar wins
  around _build_config_merge_behavior =&gt; sub { 'RIGHT_PRECEDENT' };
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
      "f_dir": "data"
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
<p>This is an additional role for MooX::ConfigFromFile to allow merging loaded configurations in a more predictable order: filename &gt; extension &gt; path. (Read: When the filename is identical, the extensions are compared, when they are identical, the locations are compared).</p>
<p>While filename and file extension are compared on character basis, the sort order of the file locations (path) is based on precedence in MooX::File::ConfigDir or File::ConfigDir, respectively. This order is defined internally in @File::ConfigDir::extensible_bases.</p> <h2>ATTRIBUTES</h2> <h3>sorted_loaded_config</h3>
<p>This role modifies the builder for <i>sorted_loaded_config</i> by sorting the loaded files from <i>raw_loaded_config</i> by filename, extension and location in the filesystem, respectively.</p>
<p>Let's assume the affected setup has a <i>CLI</i> interface named &quot;oper&quot; with <i>sub commands</i> like &quot;git&quot; provides them, too. And the company using the application does it well by defining staging environments like &quot;DEV&quot; (Development), &quot;TEST&quot; (Testing), &quot;INT&quot; (Integration) and &quot;PROD&quot; (Production). For the example, the <i>sub commands</i> shall be &quot;deploy&quot; and &quot;report&quot;.</p>
<p>This will give you possible &quot;config_prefix_map&quot;s of</p>

<pre>  # main command
  ['oper']
  ['oper', 'dev']
  ['oper', 'test']
  ['oper', 'int']
  ['oper', 'prod']
  # deploy sub-command
  ['oper', 'deploy']
  ['oper', 'deploy', 'dev']
  ['oper', 'deploy', 'test']
  ['oper', 'deploy', 'int']
  ['oper', 'deploy', 'prod']
  # report sub-command
  ['oper', 'report']
  ['oper', 'report', 'dev']
  ['oper', 'report', 'test']
  ['oper', 'report', 'int']
  ['oper', 'report', 'prod']
</pre>
<p>This will result in (let's further assume, developers prefer &quot;JSON&quot;, operators prefer &quot;YAML&quot;) following possible config filenames:</p>

<pre>  [
    # main command
    'oper.json',
    'oper.yaml',
    'oper-dev.json',
    'oper-dev.yaml',
    'oper-test.json',
    'oper-test.yaml',
    'oper-int.json',
    'oper-int.yaml',
    'oper-prod.json',
    'oper-prod.yaml',
    # deploy sub-command
    'oper-deploy.json',
    'oper-deploy.yaml',
    'oper-deploy-dev.json',
    'oper-deploy-dev.yaml',
    'oper-deploy-test.json',
    'oper-deploy-test.yaml',
    'oper-deploy-int.json',
    'oper-deploy-int.yaml',
    'oper-deploy-prod.json',
    'oper-deploy-prod.yaml',
    # report sub-command
    'oper-report.json',
    'oper-report.yaml',
    'oper-report-dev.json',
    'oper-report-dev.yaml',
    'oper-report-test.json',
    'oper-report-test.yaml',
    'oper-report-int.json',
    'oper-report-int.yaml',
    'oper-report-prod.json',
    'oper-report-prod.yaml',
  ]
</pre>
<p>For a particular invoking (&quot;oper report&quot; in &quot;int&quot; stage) following files exists:</p>

<pre>  [
    '/etc/oper.json',                 # global configuration by developers
    '/etc/oper.yaml',                 # global configuration by operating policy
    '/opt/ctrl/etc/oper.json',        # vendor configuration by developers
    '/opt/ctrl/etc/oper.yaml',        # vendor configuration by operating policy
    '/opt/ctrl/etc/oper-int.yaml',    # vendor configuration by stage operating policy
    '/opt/ctrl/etc/oper-report.yaml', # vendor configuration by report operating team
    '/home/usr4711/oper-report.yaml', # usr4711 individual configuration (e.g. for template adoption)
  ]
</pre>
<p>The default sort algorithm will deliver</p>

<pre>  [
    &quot;/etc/oper.json&quot;,
    &quot;/etc/oper.yaml&quot;,
    &quot;/home/usr4711/oper-report.yaml&quot;,
    &quot;/opt/ctrl/etc/oper-int.yaml&quot;,
    &quot;/opt/ctrl/etc/oper-report.yaml&quot;,
    &quot;/opt/ctrl/etc/oper.json&quot;,
    &quot;/opt/ctrl/etc/oper.yaml&quot;
  ]
</pre>
<p>This role will change the sort algorithm to deliver</p>

<pre>  [
    &quot;/etc/oper.json&quot;,
    &quot;/opt/ctrl/etc/oper.json&quot;,
    &quot;/etc/oper.yaml&quot;,
    &quot;/opt/ctrl/etc/oper.yaml&quot;,
    &quot;/opt/ctrl/etc/oper-int.yaml&quot;,
    &quot;/opt/ctrl/etc/oper-report.yaml&quot;,
    &quot;/home/usr4711/oper-report.yaml&quot;
  ]
</pre>
<p>Which will cause that all policy configuration will override the developer defaults and user configuration override policy settings.</p> <h2>AUTHOR</h2>
<p>Jens Rehsack, &quot;&lt;rehsack at cpan.org&gt;&quot;</p>  <h2>LICENSE AND COPYRIGHT</h2>
<p>Copyright 2018 Jens Rehsack.</p>
<p>This program is free software; you can redistribute it and/or modify it under the terms of either: the GNU General Public License as published by the Free Software Foundation; or the Artistic License.</p>
<p>See &lt;http://dev.perl.org/licenses/&gt; for more information.</p>
