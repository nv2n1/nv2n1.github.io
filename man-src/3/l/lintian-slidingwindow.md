---
title: "Lintian::SlidingWindow(3)"
name: "lintian-slidingwindow"
section: "3"
letter: "l"
url: "/docs/linux/man/3-lintian-slidingwindow/"
description: "Lintian::SlidingWindow – Lintian interface to sliding window match"
---

<p>Lintian::SlidingWindow – Lintian interface to sliding window match</p> <h2>SYNOPSIS</h2>
<pre><code>    use Lintian::SlidingWindow;
    my $sfd = Lintian::SlidingWindow-&gt;new('&lt;','someevilfile.c', sub { $_ = lc($_); });
    my $window;
    while ($window = $sfd-&gt;readwindow) {
       if (index($window, 'evil') &gt; -1) {
           if($window =~
                 m/software \s++ shall \s++
                   be \s++ used \s++ for \s++ good \s*+ ,?+ \s*+
                   not \s++ evil/xsim) {
              # do something like : tag 'license-problem-json-evil';
           }
       }
    }</code></pre><h2>DESCRIPTION</h2>
<p>Lintian::SlidingWindow provides a way of matching some pattern, including multi line pattern, without needing to fully load the file in memory.</p> <h2>CLASS METHODS</h2>
<dl> 
<dt>new(HANDLE[, BLOCKSUB[, BLOCKSIZE]])</dt> 
<dd>Create a new sliding window by reading from a given HANDLE, which must be open for reading. Optionally run BLOCKSUB against each block. Note that BLOCKSUB should apply transform byte by byte and does not depend of context. <p>Each window consists of up to two blocks of BLOCKSIZE characters.</p> </dd>
</dl> <h2>INSTANCE METHODS</h2>
<dl> 
<dt>readwindow</dt> 
<dd>Return a new block of sliding window. Return undef at end of file.</dd> 
<dt>&quot;blocksize&quot;</dt> 
 
<dt>blocknumber</dt> 
 
<dt>handle</dt> 
 
<dt>blocksub</dt> 

</dl> <h2>DIAGNOSTICS</h2>
<dl> 
<dt>no data type specified</dt> 

</dl> <h2>AUTHOR</h2>
<p>Originally written by Bastien ROUCARIES for Lintian.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-lintian/">lintian</a></b>(1)</p>
