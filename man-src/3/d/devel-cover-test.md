---
title: "Devel::Cover::Test(3)"
name: "devel-cover-test"
section: "3"
letter: "d"
url: "/docs/linux/man/3-devel-cover-test/"
description: "Devel::Cover::Test – Internal module for testing"
---

<p>Devel::Cover::Test – Internal module for testing</p> <h2>VERSION</h2>
<p>version 1.52</p> <h2>METHODS</h2> <h3>new</h3>
<pre>  my $test = Devel::Cover::Test-&gt;new($test, criteria =&gt; $string)
</pre>
<p>Constructor.</p>
<p>&quot;criteria&quot; parameter (optional, defaults to &quot;statement branch condition subroutine&quot;) is a space separated list of tokens. Supported tokens are &quot;statement&quot;, &quot;branch&quot;, &quot;condition&quot;, &quot;subroutine&quot; and &quot;pod&quot;.</p>
<p>More optional parameters are supported. Refer to &quot;get_params&quot; sub.</p> <h3>shell_quote</h3>
<pre>  my $quoted_item = shell_quote($item)
</pre>
<p>Returns properly quoted item to cope with embedded spaces.</p> <h3>perl</h3>
<pre>  my $perl = $self-&gt;perl
</pre>
<p>Returns absolute path to Perl interpreter with proper -I options (blib-wise).</p> <h3>test_command</h3>
<pre>  my $command = $self-&gt;test_command
</pre>
<p>Returns test command, made of:</p>
<dl> 
<dt>absolute path to Perl interpreter</dt> 
 
<dt>Devel::Cover -M option (if applicable)</dt> 
 
<dt>test file</dt> 
 
<dt>test file parameters (if applicable)</dt> 

</dl> <h3>cover_command</h3>
<pre>  my $command = $self-&gt;cover_command
</pre>
<p>Returns test command, made of:</p>
<dl> 
<dt>absolute path to Perl interpreter</dt> 
 
<dt>absolute path to cover script</dt> 
 
<dt>cover parameters</dt> 

</dl> <h3>test_file</h3>
<pre>  my $file = $self-&gt;test_file
</pre>
<p>Returns absolute path to test file.</p> <h3>test_file_parameters</h3>
<pre>  my $parameters = $self-&gt;test_file_parameters
</pre>
<p>Accessor to test_file_parameters property.</p> <h3>get_params</h3>
<p>Populates the keys &quot;criteria&quot;, &quot;select&quot;, &quot;test_parameters&quot;, &quot;db_name&quot;, &quot;cover_db&quot;, &quot;cover_parameters&quot; and &quot;skip&quot; using the &quot;test_file&quot; if available otherwise sets the default.</p> <h3>cover_gold</h3>
<pre>  my ($base, $v) = $self-&gt;cover_gold;
</pre>
<p>Returns the absolute path of the base to the golden file and the suffix version number.</p>
<p>$base comes from the name of the test and $v will be $] from the earliest perl version for which the golden results should be the same as for the current $]</p>
<p>$v will be overridden if installed libraries' versions dictate; for instance, if Math::BigInt is at version &gt; 1.999806, then the version of Perl will be overridden as though it is 5.26.</p> <h3>run_command</h3>
<pre>  $self-&gt;run_command($command)
</pre>
<p>Runs command, most likely obtained from &quot;test_command&quot; sub.</p> <h2>LICENCE</h2>
<p>Copyright 2001-2026, Paul Johnson (paul@pjcj.net)</p>
<p>This software is free. It is licensed under the same terms as Perl itself.</p>
<p>The latest version of this software should be available from my homepage: https://pjcj.net</p>
