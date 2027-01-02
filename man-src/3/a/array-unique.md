---
title: "Array::Unique(3)"
name: "array-unique"
section: "3"
letter: "a"
url: "/docs/linux/man/3-array-unique/"
description: "Array::Unique – Tie-able array that allows only unique values"
---

<p>Array::Unique – Tie-able array that allows only unique values</p> <h2>SYNOPSIS</h2>
<pre><code> use Array::Unique;
 tie @a, 'Array::Unique';
 Now use @a as a regular array.</code></pre><h2>DESCRIPTION</h2>
<p>This package lets you create an array which will allow only one occurrence of any value.</p>
<p>In other words no matter how many times you put in 42 it will keep only the first occurrence and the rest will be dropped.</p>
<p>You use the module via tie and once you tied your array to this module it will behave correctly.</p>
<p>Uniqueness is checked with the 'eq' operator so among other things it is case sensitive.</p>
<p>As a side effect the module does not allow undef as a value in the array.</p> <h2>EXAMPLES</h2>
<pre> use Array::Unique;
 tie @a, 'Array::Unique';
 @a = qw(a b c a d e f);
 push @a, qw(x b z);
 print &quot;@a\n&quot;;          # a b c d e f x z
</pre> <h2>DISCUSSION</h2>
<p>When you are collecting a list of items and you want to make sure there is only one occurrence of each item, you have several option:</p>
<dl> 
<dt>1) using an array and extracting the unique elements later</dt> 
<dd>You might use a regular array to hold this unique set of values and either remove duplicates on each update by that keeping the array always unique or remove duplicates just before you want to use the uniqueness feature of the array. In either case you might run a function you call @a = unique_value(@a); <p>The problem with this approach is that you have to implement the unique_value function (see later) AND you have to make sure you don't forget to call it. I would say don't rely on remembering this.</p> <p>There is good discussion about it in the 1st edition of the Perl Cookbook of O'Reilly. I have copied the solutions here, you can see further discussion in the book.</p> <p>Extracting Unique Elements from a List (Section 4.6 in the Perl Cookbook 1st ed.)</p> <p># Straightforward</p>  <pre> %seen = ();
 @uniq = ();
 foreach $item (@list) [
     unless ($seen{$item}) {
       # if we get here we have not seen it before
       $seen{$item} = 1;
       push (@uniq, $item);
    }
 }
    </pre> <p># Faster</p>  <pre> %seen = ();
 foreach $item (@list) {
   push(@uniq, $item) unless $seen{$item}++;
 }
    </pre> <p># Faster but different</p>  <pre> %seen;
 foreach $item (@list) {
   $seen{$item}++;
 }
 @uniq = keys %seen;
 # Faster and even more different
 %seen;
 @uniq = grep {! $seen{$_}++} @list;
    </pre> </dd> 
<dt>2) using a hash</dt> 
<dd>Some people use the keys of a hash to keep the items and put an arbitrary value as the values of the hash: <p>To build such a list:</p>  <pre> %unique = map { $_ =&gt; 1 } qw( one two one two three four! );
    </pre> <p>To print it:</p>  <pre> print join &quot;, &quot;, sort keys %unique;
    </pre> <p>To add values to it:</p>  <pre> $unique{$_}=1 foreach qw( one after the nine oh nine );
    </pre> <p>To remove values:</p>  <pre> delete @unique{ qw(oh nine) };
    </pre> <p>To check if a value is there:</p>  <pre> $unique{ $value };        # which is why I like to use &quot;1&quot; as my value
    </pre> <p>(thanks to Gaal Yahas for the above examples)</p> <p>There are three drawbacks I see:</p> </dd>
</dl> <dl> 
<dt>1) You type more.</dt> 
 
<dt>2) Your reader might not understand at first why did you use hash and what will be the values.</dt> 
 
<dt>3) You lose the order.</dt> 

</dl> <p>Usually non of them is critical but when I saw this the 10th time in a code I had to understand with 0 documentation I got frustrated.</p> <dl> 
<dt>3) using Array::Unique</dt> 
<dd>So I decided to write this module because I got frustrated by my lack of understanding what's going on in that code I mentioned. <p>In addition I thought it might be interesting to write this and then benchmark it.</p> <p>Additionally it is nice to have your name displayed in bright lights all over CPAN ... or at least in a module.</p> <p>Array::Unique lets you tie an array to hmmm, itself (?) and makes sure the values of the array are always unique.</p> <p>Since writing this I am not sure if I really recommend its usage. I would say stick with the hash version and document that the variable is aggregating a unique list of values.</p> </dd> 
<dt>4) Using real SET</dt> 
<dd>There are modules on CPAN that let you create and maintain SETs. I have not checked any of those but I guess they just as much of an overkill for this functionality as Unique::Array.</dd>
</dl> <h2>BUGS</h2>
<pre> use Array::Unique;
 tie @a, 'Array::Unique';
 @c = @a = qw(a b c a d e f b);
 
 @c will contain the same as @a AND two undefs at the end because
 @c you get the same length as the right most list.
</pre> <h2>TODO</h2>
<p>Test:</p>
<p>Change size of the array Elements with false values ('', '0', 0)</p>

<pre>   splice:
   splice @a;
   splice @a,  3;
   splice @a, -3;
   splice @a,  3,  5;
   splice @a,  3, -5;
   splice @a, -3,  5;
   splice @a, -3, -5;
   splice @a,  ?,  ?, @b;
</pre>
<p>Benchmark speed</p>
<p>Add faster functions that don't check uniqueness so if I know part of the data that comes from a unique source then I can speed up the process, In short shoot myself in the leg.</p>
<p>Enable optional compare with other functions</p>
<p>Write even better implementations.</p> <h2>AUTHOR</h2>
<p>Gabor Szabo &lt;gabor@pti.co.il&gt;</p> <h2>LICENSE</h2>
<p>Copyright (C) 2002-2008 Gabor Szabo &lt;gabor@pti.co.il&gt; All rights reserved. http://www.pti.co.il/</p>
<p>You may distribute under the terms of either the GNU General Public License or the Artistic License, as specified in the Perl README file.</p>
<p>No WARRANTY whatsoever.</p> <h2>CREDITS</h2>
<pre> Thanks for suggestions and bug reports to 
 Szabo Balazs (dLux)
 Shlomo Yona
 Gaal Yahas
 Jeff 'japhy' Pinyan
 Werner Weichselberger
</pre> <h2>VERSION</h2>
<p>Version: 0.08</p>
<p>Date: 2008 June 04</p>
