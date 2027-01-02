---
title: "Declare::Constraints::Simple::Library::General(3)"
name: "declare-constraints-simple-library-general"
section: "3"
letter: "d"
url: "/docs/linux/man/3-declare-constraints-simple-library-general/"
description: "Declare::Constraints::Simple::Library::General – General Constraints"
---

<p>Declare::Constraints::Simple::Library::General – General Constraints</p> <h2>SYNOPSIS</h2>
<pre><code>  # custom error messages
  my $constraint = 
    And( Message( 'You need to specify a Value', IsDefined ),
         Message( 'The specified Value is not an Int', IsInt ));
  # build results
  my $valid   = ReturnTrue;
  my $invalid = ReturnFalse('Just because');</code></pre><h2>DESCRIPTION</h2>
<p>This library is meant to contain those constraints and constraint-like elements that apply generally to the whole framework.</p> <h2>CONSTRAINTS</h2> <h3>Message($message, $constraint)</h3>
<p>Overrides the &quot;message&quot; set on the result object for failures in $constraint. For example:</p>

<pre>  my $message = 'How hard is it to give me a number?';
  my $constraint = Message($message, IsNumber);
  my $result = $constraint-&gt;('duh...');
  print $result-&gt;message, &quot;\n&quot;;
</pre>
<p>The &quot;Message&quot; constraint overrides the error message returned by it's whole subtree, however, the &quot;Message&quot; specification nearest to the point of failure will win. So while this</p>

<pre>  my $constraint = Message( 'Foo',
                            IsArrayRef( Message( 'Bar', IsInt )));
  my $result = $constraint-&gt;(['I am not an Integer']);
  print $result-&gt;message;
</pre>
<p>will print &quot;Bar&quot;, this</p>

<pre>  my $result = $constraint-&gt;('I\'m not even an ArrayRef');
  print $result-&gt;message;
</pre>
<p>will output &quot;Foo&quot;.</p> <h3>Scope($name, $constraint)</h3>
<p>Executes the passed $constraint in a newly generated scope named $name.</p> <h3>SetResult($scope, $name, $constraint)</h3>
<p>Stores the result ov an evaluation of $constraint in $scope under $name.</p> <h3>IsValid($scope, $name)</h3>
<p>Returns a true result if the result $name, which has to have been stored previously in the scope named $scope, was valid.</p> <h3><b>ReturnTrue()</b></h3>
<p>Returns a true result.</p> <h3>ReturnFalse($msg)</h3>
<p>Returns a false result containing $msg as error message.</p> <h2>SEE ALSO</h2>
<p>Declare::Constraints::Simple, Declare::Constraints::Simple::Library</p> <h2>AUTHOR</h2>
<p>Robert 'phaylon' Sedlacek &quot;&lt;phaylon@dunkelheit.at&gt;&quot;</p> <h2>LICENSE AND COPYRIGHT</h2>
<p>This module is free software, you can redistribute it and/or modify it under the same terms as perl itself.</p>
