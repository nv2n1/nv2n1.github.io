---
title: "PDL::Dataflow(3)"
name: "pdl-dataflow"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pdl-dataflow/"
description: "PDL::Dataflow – description of the dataflow implementation and philosophy"
---

<p>PDL::Dataflow -- description of the dataflow implementation and philosophy</p> <h2>SYNOPSIS</h2>
<pre><code>        pdl&gt; $x = zeroes(10);
        pdl&gt; $y = $x-&gt;slice("2:4:2");
        pdl&gt; $y ++;
        pdl&gt; print $x;
        [0 0 1 0 1 0 0 0 0 0]</code></pre><h2>DESCRIPTION</h2>
<p>As of 2.079, this is now a description of the current implementation, together with some design thoughts from its original author, Tuomas Lukka.</p>
<p>Two-directional dataflow (which implements &quot;-&gt;slice()&quot; etc.) is fully functional, as shown in the SYNOPSIS. One-way is implemented, but with restrictions.</p> <h2>TWO-WAY</h2>
<p>Just about any function which returns some subset of the values in some ndarray will make a binding. $y has become effectively a window to some sub-elements of $x. You can also define your own routines that do different types of subsets. If you don't want $y to be a window to $x, you must do</p>

<pre>        $y = $x-&gt;slice(&quot;some parts&quot;)-&gt;sever;
</pre>
<p>The &quot;sever&quot; destroys the &quot;slice&quot; transform, thereby turning off all dataflow between the two ndarrays.</p> <h3>Type conversions</h3>
<p>This works, thanks to a two-way flowing transform that implements type-conversions, particularly for supplied outputs of the &quot;wrong&quot; type for the given transform:</p>

<pre>  pdl&gt; $a_bad = pdl double, '[1 BAD 3]';
  pdl&gt; $b_float = zeroes float, 3;
  pdl&gt; $a_bad-&gt;assgn($b_float); # could be written as $b_float .= $a_bad
  pdl&gt; p $b_float-&gt;badflag;
  1
  pdl&gt; p $b_float;
  [1 BAD 3]
</pre> <h2>ONE-WAY</h2>
<p>You need to explicitly turn on one-way dataflow on an ndarray to activate it for non-flowing operations (see &quot;flowing&quot; in PDL::Core), so</p>

<pre>        pdl&gt; $x = pdl 2,3,4;
        pdl&gt; $y = $x-&gt;flowing * 2;
        pdl&gt; print $y;
        [4 6 8]
        pdl&gt; $x-&gt;set(0,5);
        pdl&gt; print $y;
        [10 6 8]
</pre>
<p>&quot;flowing&quot; operates by turning on a flag that the core turns off immediately after acting on it (rather like &quot;inplace&quot;), so it only operates on the next operation (aka transform) called on that ndarray, making that operation be a forward-flowing one. That lasts until the output(s) of that operation get &quot;sever&quot;ed.</p>
<p>It is not possible to turn on backwards dataflow (such as is used by &quot;slice&quot;-type operations), because there is no general way for PDL (or maths, in fact) to know how to reverse most operations - consider &quot;$z = $x * $y&quot;, then adding one to $z.</p>
<p>Consider the following code:</p>

<pre>        $u = sequence(3,3);
        $v = ones(3,3);
        $w = $u-&gt;flowing + $v-&gt;flowing;
        $y = $w-&gt;flowing + 1;
        $x = $w-&gt;diagonal(0,1);
        $z = $w-&gt;flowing + 2;
</pre>
<p>As of 2.090, $x will <i>not</i> have backward dataflow. This is because PDL turns that off, on detecting an input with forward-only dataflow. This means PDL will only create directed <i>acyclic</i> graphs of dataflow. It also means you can only modify the contents of $x by modifying its &quot;upstream&quot; data sources.</p>
<p>What do $x, $y, and $z contain now?</p>

<pre>        pdl&gt; p $x
        [1 5 9]
        pdl&gt; p $y
        [
         [ 2  3  4]
         [ 5  6  7]
         [ 8  9 10]
        ]
        pdl&gt; p $z
        [
         [ 3  4  5]
         [ 6  7  8]
         [ 9 10 11]
        ]
</pre>
<p>What about when $u is changed and a recalculation is triggered?</p>

<pre>        pdl&gt; $u += 7;
        pdl&gt; p $x
        [8 12 16]
        pdl&gt; p $y
        [
         [ 9 10 11]
         [12 13 14]
         [15 16 17]
        ]
        pdl&gt; p $z
        [
         [10 11 12]
         [13 14 15]
         [16 17 18]
        ]
</pre> <h3>Example of dataflow to implement 3D space calculations</h3>
<p>This is a complete, working example that demonstrates the use of enduring &quot;flowing&quot; relationships to model 3D entities, through a few transformations:</p>

<pre>  {package PDL::3Space;
  use PDL;
  sub new { my ($class, $parent) = @_;
    my $self = bless {basis_local=&gt;identity(3), origin_local=&gt;zeroes(3)}, $class;
    if (defined $parent) {
      $self-&gt;{parent} = $parent;
      $self-&gt;{basis} = $self-&gt;{basis_local}-&gt;flowing x $parent-&gt;{basis}-&gt;flowing;
      $self-&gt;{origin} = ($self-&gt;{origin_local}-&gt;flowing x $self-&gt;{basis}-&gt;flowing)-&gt;flowing + $parent-&gt;{origin}-&gt;flowing;
    } else {
      $self-&gt;{basis} = $self-&gt;{basis_local};
      $self-&gt;{origin} = $self-&gt;{origin_local}-&gt;flowing x $self-&gt;{basis}-&gt;flowing;
    }
    $self;
  }
  use overload '&quot;&quot;' =&gt; sub {$_[0]{basis}-&gt;glue(1,$_[0]{origin}).''};
  sub basis_update { $_[0]{basis_local} .= $_[1] x $_[0]{basis_local} }
  sub origin_move { $_[0]{origin_local} += $_[1] }
  sub local { my $local = PDL::3Space-&gt;new; $local-&gt;{$_} .= $_[0]{$_} for qw(basis_local origin_local); $local}
  }
</pre>
<p>This is the class, heavily inspired by Math::3Space, and following discussions on interoperation between that and PDL (see &lt;https://github.com/nrdvana/perl-Math-3Space/pull/8&gt;). The &quot;basis&quot; and &quot;origin&quot; members are &quot;subscribed&quot; to both their own local basis and origin, and their parent's if any. The &quot;basis_update&quot; and &quot;origin_move&quot; methods only update the local members, and &quot;basis_update&quot; does so in terms of its previous value.</p>
<p>The demonstrating code has a boat, and bird within its frame of reference. Note that the &quot;local&quot; origin still gets affected by its local basis.</p>
<p>The basis and origin are always in global coordinates, and thanks to dataflow, are only recalculated on demand.</p>

<pre>  $rot_90_about_z = PDL-&gt;pdl([0,1,0], [-1,0,0], [0,0,1]);
  $boat = PDL::3Space-&gt;new;
  print &quot;boat=$boat&quot;;
  $bird = PDL::3Space-&gt;new($boat);
  print &quot;bird=$bird&quot;;
  # boat=
  # [
  #  [1 0 0]
  #  [0 1 0]
  #  [0 0 1]
  #  [0 0 0]
  # ]
  # bird=
  # [
  #  [1 0 0]
  #  [0 1 0]
  #  [0 0 1]
  #  [0 0 0]
  # ]
  $boat-&gt;basis_update($rot_90_about_z);
  print &quot;after boat rot:\nboat=$boat&quot;;
  print &quot;bird=$bird&quot;;
  # after boat rot:
  # boat=
  # [
  #  [ 0  1  0]
  #  [-1  0  0]
  #  [ 0  0  1]
  #  [ 0  0  0]
  # ]
  # bird=
  # [
  #  [ 0  1  0]
  #  [-1  0  0]
  #  [ 0  0  1]
  #  [ 0  0  0]
  # ]
  $boat-&gt;origin_move(PDL-&gt;pdl(1,0,0));
  print &quot;after boat move:\nboat=$boat&quot;;
  print &quot;bird=$bird&quot;;
  print &quot;bird local=&quot;.$bird-&gt;local;
  # after boat move:
  # boat=
  # [
  #  [ 0  1  0]
  #  [-1  0  0]
  #  [ 0  0  1]
  #  [ 0  1  0]
  # ]
  # bird=
  # [
  #  [ 0  1  0]
  #  [-1  0  0]
  #  [ 0  0  1]
  #  [ 0  1  0]
  # ]
  # bird local=
  # [
  #  [1 0 0]
  #  [0 1 0]
  #  [0 0 1]
  #  [0 0 0]
  # ]
  $bird-&gt;basis_update($rot_90_about_z);
  $bird-&gt;origin_move(PDL-&gt;pdl(1,0,1));
  print &quot;after bird rot and move:\nbird=$bird&quot;;
  print &quot;bird local=&quot;.$bird-&gt;local;
  # after bird rot and move:
  # bird=
  # [
  #  [-1  0  0]
  #  [ 0 -1  0]
  #  [ 0  0  1]
  #  [-1  1  1]
  # ]
  # bird local=
  # [
  #  [ 0  1  0]
  #  [-1  0  0]
  #  [ 0  0  1]
  #  [ 0  1  1]
  # ]
  $boat-&gt;basis_update(PDL::MatrixOps::identity(3) * 2);
  print &quot;after boat expand:\nboat=$boat&quot;;
  print &quot;bird=$bird&quot;;
  # after boat expand:
  # boat=
  # [
  #  [ 0  2  0]
  #  [-2  0  0]
  #  [ 0  0  2]
  #  [ 0  2  0]
  # ]
  # bird=
  # [
  #  [-2  0  0]
  #  [ 0 -2  0]
  #  [ 0  0  2]
  #  [-2  2  2]
  # ]
</pre> <h2>LAZY EVALUATION</h2>
<p>In one-way flow context like the above, with:</p>

<pre>        pdl&gt; $y = $x * 2;
</pre>
<p>nothing will have been calculated at this point. Even the memory for the contents of $y has not been allocated. Only the command</p>

<pre>        pdl&gt; print $y
</pre>
<p>will actually cause $y to be calculated. This is important to bear in mind when doing performance measurements and benchmarks as well as when tracking errors.</p>
<p>There is an explanation for this behaviour: it may save cycles but more importantly, imagine the following:</p>

<pre>        $x = pdl 2,3,4;
        $y = pdl 5,6,7;
        $z = $x-&gt;flowing + $y-&gt;flowing;
        $x-&gt;setdims([4]);
        $y-&gt;setdims([4]);
        print $z;
</pre>
<p>Now, if $z were evaluated between the two resizes, an error condition of incompatible sizes would occur.</p>
<p>What happens in the current version is that resizing $x raises a flag in $z: &quot;PDL_PARENTDIMSCHANGED&quot; and $y just raises the same flag again. When $z is next evaluated, the flags are checked and it is found that a recalculation is needed.</p>
<p>Of course, lazy evaluation can sometimes make debugging more painful because errors may occur somewhere where you'd not expect them.</p> <h2>FAMILIES</h2>
<p>This is one of the more intricate concepts of dataflow. In order to make dataflow work like you'd expect, a rather strange concept must be introduced: families. Let us make a diagram of the one-way flow example - it uses a hypergraph because the transforms (with &quot;+&quot;) are connectors between ndarrays (with &quot;*&quot;):</p>

<pre>       u*   *v
         \ /
          +(plus)
          |
   1*     *w
     \   /|\
      \ / | \
 (plus)+  |  +(diagonal)
       |  |  |
      y*  |  *x
          |
          | *1
          |/
          +(plus)
          |
         z*
</pre>
<p>This is what PDL actually has in memory after the first three lines. When $x is changed, $w changes due to &quot;diagonal&quot; being a two-way operation.</p>
<p>If you want flow from $w, you opt in using &quot;$w-&gt;flowing&quot; (as shown in this scenario). If you didn't, then don't enable it. If you have it but want to stop it, call &quot;$ndarray-&gt;sever&quot;. That will destroy the ndarray's &quot;trans_parent&quot; (here, a node marked with &quot;+&quot;), and as you can visually tell, will stop changes flowing thereafter. If you want to leave the flow operating, but get a copy of the ndarray at that point, use &quot;$ndarray-&gt;copy&quot; - it will have the same data at that moment, but have no flow relationships.</p> <h2>EVENTS</h2>
<p>There is the start of a mechanism to bind events onto changed data, intended to allow this to work:</p>

<pre>        pdl&gt; $x = pdl 2,3,4
        pdl&gt; $y = $x + 1;
        pdl&gt; $c = $y * 2;
        pdl&gt; $c-&gt;bind( sub { print &quot;A now: $x, C now: $c\n&quot; } )
        pdl&gt; PDL::dowhenidle();
        A now: [2,3,4], C now: [6 8 10]
        pdl&gt; $x-&gt;set(0,1);
        pdl&gt; $x-&gt;set(1,1);
        pdl&gt; PDL::dowhenidle();
        A now: [1,1,4], C now: [4 4 10]
</pre>
<p>This hooks into PDL's &quot;magic&quot; which resembles Perl's, but does not currently operate.</p>
<p>There would be many kinds of uses for this feature: self-updating charts, for instance. It is not yet fully clear whether it would be most useful to queue up changes (useful for doing asynchronously, e.g. when idle), or to activate things immediately.</p>
<p>In the 2022 era of both GPUs and multiple cores, it is a pity that Perl's dominant model remains single-threaded on CPU, but PDL can use multi-cores for CPU processing (albeit controlled in a single-threaded style) - see PDL::ParallelCPU. It is planned that PDL will gain the ability to use GPUs, and there might be a way to hook that up albeit probably with an event loop to &quot;subscribe&quot; to GPU events.</p> <h2>TRANSFORMATIONS</h2>
<p>PDL implements nearly everything (except for XS oddities like &quot;set&quot;) using transforms which connect ndarrays. This includes data transformations like addition, &quot;slicing&quot; to access/operate on subsets, and data-type conversions (which have two-way dataflow, see &quot;Type conversions&quot;).</p>
<p>This does not currently include a resizing transformation, and &quot;setdims&quot; mutates its input. This is intended to change.</p> <h2>AUTHOR</h2>
<p>Copyright(C) 1997 Tuomas J. Lukka (lukka@fas.harvard.edu). Same terms as the rest of PDL.</p>
