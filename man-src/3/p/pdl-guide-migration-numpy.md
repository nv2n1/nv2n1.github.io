---
title: "PDL::Guide::Migration::NumPy(3)"
name: "pdl-guide-migration-numpy"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pdl-guide-migration-numpy/"
description: "PDL::Guide::Migration::NumPy – A Rosetta Stone for the NumPy professional"
---

<p>PDL::Guide::Migration::NumPy – A Rosetta Stone for the NumPy professional</p> <h2>DESCRIPTION</h2>
<p>If you know NumPy, you already know 90% of PDL. Both systems provide N-dimensional arrays (ndarrays), broadcasting, and vectorised C-speed operations.</p>
<p>PDL's primary advantages are its <b>integrated multi-threading</b>, <b>memory efficiency</b>, and <b>native C-interop</b>.</p> <h3>Terminology Mapping</h3>
<dl> 
<dt><b>ndarray</b></dt> 
<dd>The core data object. Known as <b>ndarray</b> in NumPy and PDL.</dd> 
<dt><b>Broadcasting</b></dt> 
<dd>The process of applying an operation to sub-sections of data. Same in PDL as in NumPy.</dd> 
<dt><b>Dimension 0</b></dt> 
<dd>The first (leftmost) index. In PDL, this is the &quot;fastest&quot; dimension in memory (contiguous).</dd> 
<dt><b>Virtual ndarray</b></dt> 
<dd>A slice or transformation that shares memory with its parent. Known as a <b>View</b> in NumPy.</dd> 
<dt><b>Physicalise</b></dt> 
<dd>Forcing a virtual ndarray to become a contiguous, independent block of memory. Similar to NumPy's <b>copy()</b> or <b>ascontiguousarray()</b>. In PDL, changes to the &quot;parent&quot; ndarray get transmitted to the &quot;child&quot;, and vice-versa, even if the child is physicalised. This can be prevented by &quot;sever&quot;ing the child.</dd>
</dl> <h3>The &quot;Mental Model&quot; Shift</h3>
<dl> 
<dt><b>1. Dimension Order and Layout</b></dt> 
<dd>PDL follows a C-like memory layout where the <b>0-th</b> (first) dimension is the &quot;fastest&quot; in memory.  <pre>  # NumPy: a(rows, cols) -&gt; cols are contiguous
  # PDL:   $a(cols, rows) -&gt; cols are contiguous
    </pre> <p>Both systems store rows contiguously in memory, but they label the indices differently. In PDL, the first index is the <b>column</b>.</p> </dd> 
<dt><b>2. Automatic Threading</b></dt> 
<dd>PDL automatically distributes operations across CPU cores via POSIX threads. You don't need to manage pools or use &quot;multiprocessing&quot; for standard numerical tasks.</dd>
</dl> <h3>Slicing and Dicing</h3>
<p>NumPy users rely heavily on &quot;a[start:stop:step]&quot; notation. PDL provides two ways to achieve this: the core <b>slice</b> method and the <b>PDL::NiceSlice</b> source filter. Note that PDL uses <b>inclusive</b> ranges.</p>
<p><i>1. Core Syntax (The slice method)</i></p>
<p>The &quot;slice&quot; method is always available and does not require a filter.</p>

<pre>  # NumPy: a[0:5] (0,1,2,3,4)      # PDL: $a-&gt;slice(&quot;0:4&quot;)
                                          $sub = $a-&gt;slice(&quot;0:4&quot;);
  # Reverse a dimension
  # NumPy: a[::-1]                 # PDL: $a-&gt;slice(&quot;-1:0&quot;)
                                          $rev = $a-&gt;slice(&quot;-1:0&quot;);
</pre>
<p><i>2. Modern Syntax (PDL::NiceSlice)</i></p>
<p>For a NumPy-like experience, <b>PDL::NiceSlice</b> allows you to use variables directly in parentheses.</p>

<pre>  use PDL::NiceSlice;
  # NumPy                          # PDL
  subset = a[0:5, :]               $subset = $a(0:4, :);
  rev = a[::-1, ::2]               $rev = $a(-1:0, 0:-1:2);
</pre> <h3>Syntax Rosetta Stone</h3>
<p><i>Creation and Inspection</i></p>

<pre>  # NumPy                          # PDL
  a = np.array([1,2,3])            $a = pdl(1,2,3);
  b = np.arange(10)                $b = sequence(10);
  c = np.zeros((3,3))              $c = zeros(3,3);
  print(a.shape)                   print $a-&gt;dims;
  print(a.dtype)                   print $a-&gt;type;
</pre>
<p><i>Operations</i></p>

<pre>  # NumPy                          # PDL
  res = a + b                      $res = $a + $b;
  res = np.dot(a, b)               $res = $a x $b;
  res = a.sum(axis=0)              $res = $a-&gt;sumover;
</pre> <h3>In-place Operations (Memory Efficiency)</h3>
<p>In NumPy, you prevent memory allocation by passing an &quot;out=&quot; argument. PDL uses an <b>inplace</b> flag, which tells the next method in the chain to modify the ndarray rather than creating a new one.</p>

<pre>  # NumPy                          # PDL
  np.sqrt(a, out=a)                $a-&gt;inplace-&gt;sqrt;
  a += 5                           $a += 5; (auto-inplace)
</pre>
<p>This is particularly powerful for large datasets where you want to chain operations without doubling your RAM usage.</p> <h3>Computed Assignment (Copying into Slices)</h3>
<p>In NumPy, you assign values to a slice using the standard &quot;=&quot; operator. In PDL, the <b>.=</b> (data assignment) operator is used to copy values into the memory pointed to by a slice.</p>

<pre>  # NumPy                          # PDL
  a[0:5, 0:5] = 10                 $a(0:4, 0:4) .= 10;
  # Copying one ndarray into a slice
  # NumPy: a[0:5] = b              # PDL: $a(0:4) .= $b
  $a(0:4) .= $b;
</pre>
<p><i>Why not use &quot;=&quot;?</i></p>
<p>In PDL, <b>=</b> is a reference assignment. Writing &quot;$a(0:4) = $b&quot; does nothing to $a. Using <b>.=</b> ensures the data reaches the intended physical destination.</p> <h3>Note on &quot;Physical&quot; vs &quot;Virtual&quot; ndarrays</h3>
<p>NumPy's <b>views</b> are similar to PDL's <b>virtual ndarrays</b>. When you slice an ndarray in PDL, it doesn't copy the data; it creates a &quot;window&quot; into the original.</p>
<p>If you modify a slice <b>inplace</b>, the original ndarray changes too:</p>

<pre>  $a = zeroes(10, 10);
  $slice = $a(0:4, 0:4);
  $slice .= 5; # Original $a now has a 5x5 block of 5s
</pre> <h3>Broadcasters</h3>
<p>In NumPy, you &quot;broadcast&quot; a smaller array over a larger one. In PDL, you can also do this.</p>

<pre>  $a = sequence(10, 10);
  $b = pdl(1, 2, 3, 4, 5, 6, 7, 8, 9, 10);
  # Adds $b to every row of $a
  $c = $a + $b;
</pre> <h2>SEE ALSO</h2>
<p>PDL::Indexing, PDL::NiceSlice, PDL::Course, PDL::ParallelCPU</p>
<p>And a translation of the PDL API into NumPy: &lt;https://github.com/dkogan/numpysane/#whats-wrong-with-existing-numpy-functions&gt;</p>
