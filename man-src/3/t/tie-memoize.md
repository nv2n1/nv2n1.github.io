---
title: "Tie::Memoize(3)"
name: "tie-memoize"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tie-memoize/"
description: "Tie::Memoize – add data to hash when needed"
---

<p>Tie::Memoize – add data to hash when needed</p> <h2>SYNOPSIS</h2>
<pre><code>  require Tie::Memoize;
  tie %hash, 'Tie::Memoize',
      \&amp;fetch,                  # The rest is optional
      $DATA, \&amp;exists,
      {%ini_value}, {%ini_existence};</code></pre><h2>DESCRIPTION</h2>
<p>This package allows a tied hash to autoload its values on the first access, and to use the cached value on the following accesses.</p>
<p>Only read-accesses (via fetching the value or &quot;exists&quot;) result in calls to the functions; the modify-accesses are performed as on a normal hash.</p>
<p>The required arguments during &quot;tie&quot; are the hash, the package, and the reference to the &quot;FETCH&quot;ing function. The optional arguments are an arbitrary scalar $data, the reference to the &quot;EXISTS&quot; function, and initial values of the hash and of the existence cache.</p>
<p>Both the &quot;FETCH&quot;ing function and the &quot;EXISTS&quot; functions have the same signature: the arguments are &quot;$key, $data&quot;; $data is the same value as given as argument during <b>tie()</b>ing. Both functions should return an empty list if the value does not exist. If &quot;EXISTS&quot; function is different from the &quot;FETCH&quot;ing function, it should return a TRUE value on success. The &quot;FETCH&quot;ing function should return the intended value if the key is valid.</p> <h2>Inheriting from <b>Tie::Memoize</b></h2>
<p>The structure of the <b>tied()</b> data is an array reference with elements</p>

<pre>  0:  cache of known values
  1:  cache of known existence of keys
  2:  FETCH  function
  3:  EXISTS function
  4:  $data
</pre>
<p>The rest is for internal usage of this package. In particular, if TIEHASH is overwritten, it should call SUPER::TIEHASH.</p> <h2>EXAMPLE</h2>
<pre>  sub slurp {
    my ($key, $dir) = shift;
    open my $h, '&lt;', &quot;$dir/$key&quot; or return;
    local $/; &lt;$h&gt;                      # slurp it all
  }
  sub exists { my ($key, $dir) = shift; return -f &quot;$dir/$key&quot; }
  tie %hash, 'Tie::Memoize', \&amp;slurp, $directory, \&amp;exists,
      { fake_file1 =&gt; $content1, fake_file2 =&gt; $content2 },
      { pretend_does_not_exists =&gt; 0, known_to_exist =&gt; 1 };
</pre>
<p>This example treats the slightly modified contents of $directory as a hash. The modifications are that the keys <i>fake_file1</i> and <i>fake_file2</i> fetch values $content1 and $content2, and <i>pretend_does_not_exists</i> will never be accessed. Additionally, the existence of <i>known_to_exist</i> is never checked (so if it does not exists when its content is needed, the user of %hash may be confused).</p> <h2>BUGS</h2>
<p>FIRSTKEY and NEXTKEY methods go through the keys which were already read, not all the possible keys of the hash.</p> <h2>AUTHOR</h2>
<p>Ilya Zakharevich &lt;mailto:perl-module-hash-memoize@ilyaz.org&gt;.</p>
