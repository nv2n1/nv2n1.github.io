---
title: "Tk::Animation(3)"
name: "tk-animation"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tk-animation/"
description: "Tk::Animation – Display sequence of Tk::Photo images"
---

<p>Tk::Animation – Display sequence of Tk::Photo images</p> <h2>SYNOPSIS</h2>
<pre><code>  use Tk::Animation
  my $img = $widget-&gt;Animation('-format' =&gt; 'gif', -file =&gt; 'somefile.gif');
  $img-&gt;add_frame(@images);
  $img-&gt;start_animation;
  $img-&gt;start_animation( $period );
  $img-&gt;next_image;
  $img-&gt;prev_image;
  $img-&gt;set_image( 0 .. $#frames );
  $img-&gt;pause_animation;
  $img-&gt;resume_animation( $period );
  $img-&gt;fast_forward( $multiplier );
  $img-&gt;fast_reverse( $multiplier );
  $img-&gt;stop_animation;
  $img-&gt;set_disposal_method( $boolean );</code></pre><h2>DESCRIPTION</h2>
<p>In the simple case when &quot;Animation&quot; is passed a GIF89 style GIF with multiple 'frames', it will build an internal array of &quot;Photo&quot; images.</p>
<p>The &quot;add_frame&quot; method adds images to the sequence. It is provided to allow animations to be constructed from separate images. All images must be &quot;Photo&quot;s and should all be the same size.</p>
<p>start_animation($period) then initiates a &quot;repeat&quot; with specified <i>$period</i><i></i> to sequence through these images. As for raw &quot;repeat&quot; <i></i><i>$period</i><i></i> is in milliseconds, for a 50Hz monitor it should be at least 20ms. If <i></i><i>$period</i><i></i> is omitted it is determined from the GIF metadata (see below), or if this is not possible it defaults to 100 milliseconds.</p>
<p>&quot;stop_animation&quot; cancels the &quot;repeat&quot; and resets the image to the first image in the sequence.</p>
<p>For fine-grained control &quot;next_image&quot; and &quot;prev_image&quot; move one frame forward or backward. &quot;set_image&quot; randomly positions the animation to a particular frame.</p>
<p>&quot;pause_animation&quot; pauses the movie and &quot;resume_animation&quot; continues from the pause point.</p>
<p>&quot;fast_forward&quot; and &quot;fast_reverse&quot; speed through the movie either forwards or backwards. $multiplier specifies how much faster the animation moves.</p>
<p>If Image::Info is installed, then the repeat period time and disposal method of GIF animations are determined from the GIF metadata directly. Otherwise the disposal method must be set manually by using &quot;set_disposal_method&quot; (1 for blanking the previous images, 0 for leaving the previous images as is). The repeat period time may be given in the &quot;start_animation&quot; method.</p> <h2>NOTES</h2>
<p>&quot;set_disposal_method&quot; was formerly known as &quot;blank&quot; method, but the naming of this method was a mistake.</p>
<p>If the disposal method is not set correctly, either by &quot;set_disposal_method&quot; or by determining from the GIF metadata, then the following may happen: By default Animation leaves the previous movie frame in the animation photo. Many times overlaying subsequent frames produces a composite that looks blurred.</p> <h2>BUGS</h2>
<p>This module should not depend on a module which is not declared as a dependency (Image::Info).</p>
<p>The delays between images may vary in a GIF animation. This cannot be handled by this module yet.</p>
<p>The handling of the various disposal methods is not correct.</p>
