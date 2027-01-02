---
title: "Test::MockFile::Plugin::FileTemp(3)"
name: "test-mockfile-plugin-filetemp"
section: "3"
letter: "t"
url: "/docs/linux/man/3-test-mockfile-plugin-filetemp/"
description: "Test::MockFile::Plugin::FileTemp – Plugin to allow File::Temp calls"
---

<p>Test::MockFile::Plugin::FileTemp – Plugin to allow File::Temp calls</p> <h2>SYNOPSIS</h2>
<pre><code>  use Test::MockFile 'strict', plugin =&gt; 'FileTemp';
  # using FileTemp plugin, all calls from FileTemp bypass the Test::MockFile strict mode
  my $dir = File::Temp-&gt;newdir();
  ok opendir( my $dh, "$dir" );
  ok open( my $f, '&gt;', "$dir/myfile.txt" );</code></pre><h2>DESCRIPTION</h2>
<p>Test::MockFile::Plugin::FileTemp provides plugin to Test::MockFile to authorize any calls from File::Temp package.</p> <h2>METHODS</h2> <h3>register( $self )</h3>
<p>Public method to register the plugin.</p> <h2>SEE ALSO</h2>
<p>Test::MockFile, Test::MockFile::Plugins, Test::MockModule</p>
