---
title: "Algorithm::HyperLogLog(3)"
name: "algorithm-hyperloglog"
section: "3"
letter: "a"
url: "/docs/linux/man/3-algorithm-hyperloglog/"
description: "Algorithm::HyperLogLog – Implementation of the HyperLogLog cardinality estimation algorithm"
---

<p>Algorithm::HyperLogLog – Implementation of the HyperLogLog cardinality estimation algorithm</p> <h2>SYNOPSIS</h2>
<pre><code>  use Algorithm::HyperLogLog;
  
  my $hll = Algorithm::HyperLogLog-&gt;new(14);
  
  while(&lt;&gt;){
      $hll-&gt;add($_);
  }
  
  my $cardinality = $hll-&gt;estimate(); # Estimate cardinality
  $hll-&gt;dump_to_file('hll_register.dump');# Dumps internal data</code></pre><p>Construct object from dumped file.</p><pre><code>  use Algorithm::HyperLogLog;
  
  # Restore internal state 
  my $hll = Algorithm::HyperLogLog-&gt;new_from_file('hll_register.dump');</code></pre><h2>DESCRIPTION</h2>
<p>This module is implementation of the HyperLogLog algorithm.</p>
<p>HyperLogLog is an algorithm for estimating the cardinality of a set.</p> <h2>METHODS</h2> <h3>new($b)</h3>
<p>Constructor.</p>
<p>`$b` is the parameter for determining register size. (The register size is 2^$b.)</p>
<p>`$b` must be a integer between 4 and 16.</p> <h3>new_from_file($filename)</h3>
<p>This method constructs object and restore the internal data of object from dumped file(dumped by <b>dump_to_file()</b> method).</p> <h3>dump_to_file($filename)</h3>
<p>This method dumps the internal data of an object to a file.</p> <h3>add($data)</h3>
<p>Adds element to the cardinality estimator.</p> <h3><b>estimate()</b></h3>
<p>Returns estimated cardinality value in floating point number.</p> <h3>merge($other)</h3>
<p>Merges the estimate from 'other' into this object, returning the estimate of their union.</p> <h3><b>register_size()</b></h3>
<p>Return number of register.(In the XS implementation, this equals size in bytes)</p> <h3><b>XS()</b></h3>
<p>If using XS backend, this method return true value.</p> <h2>SEE ALSO</h2>
<p>Philippe Flajolet, Éric Fusy, Olivier Gandouet and Frédéric Meunier. HyperLogLog: the analysis of a near-optimal cardinality estimation algorithm. 2007 Conference on Analysis of Algorithms, DMTCS proc. AH, pp. 127–146, 2007. &lt;http://algo.inria.fr/flajolet/Publications/FlFuGaMe07.pdf&gt;</p> <h2>AUTHOR</h2>
<p>Hideaki Ohno &lt;hide.o.j55 {at} gmail.com&gt;</p> <h2>THANKS TO</h2>
<p>MurmurHash3(&lt;https://github.com/PeterScott/murmur3&gt;)</p>
<dl> 
<dt>Austin Appleby</dt> 
 
<dt>Peter Scott</dt> 

</dl> <h2>LICENSE</h2>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
