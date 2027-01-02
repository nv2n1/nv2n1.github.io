---
title: "Bio::Graphics::Pictogram(3)"
name: "bio-graphics-pictogram"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-graphics-pictogram/"
description: "Bio::Graphics::Pictogram – generate SVG output of Pictogram display for consensus motifs"
---

<p>Bio::Graphics::Pictogram – generate SVG output of Pictogram display for consensus motifs</p> <h2>SYNOPSIS</h2>
<pre><code>  use Bio::Graphics::Pictogram;
  use Bio::SeqIO;
  my $sio = Bio::SeqIO-&gt;new(-file=&gt;$ARGV[0],-format=&gt;'fasta');
  my @seq;
  while(my $seq = $sio-&gt;next_seq){
    push @seq, $seq;
  }
  my $picto = Bio::Graphics::Pictogram-&gt;new(-width=&gt;"800",
                                            -height=&gt;"500",
                                            -fontsize=&gt;"60",
                                            -plot_bits=&gt;1,
                                            -background=&gt;{
                                                          'A'=&gt;0.25,
                                                          'C'=&gt;0.18,
                                                          'T'=&gt;0.32,
                                                          'G'=&gt;0.25},
                                            -color=&gt;{'A'=&gt;'red',
                                                     'G'=&gt;'blue',
                                                     'C'=&gt;'green',
                                                     'T'=&gt;'magenta'});
  my $svg = $picto-&gt;make_svg(\@seq);
  print $svg-&gt;xmlify."\n";
  #Support for Bio::Matrix::PSM::SiteMatrix now included
   use Bio::Matrix::PSM::IO;
   my $picto = Bio::Graphics::Pictogram-&gt;new(-width=&gt;"800",
                                            -height=&gt;"500",
                                            -fontsize=&gt;"60",
                                            -plot_bits=&gt;1,
                                            -background=&gt;{
                                                          'A'=&gt;0.25,
                                                          'C'=&gt;0.18,
                                                          'T'=&gt;0.32,
                                                          'G'=&gt;0.25},
                                            -color=&gt;{'A'=&gt;'red',
                                                     'G'=&gt;'blue',
                                                     'C'=&gt;'green',
                                                     'T'=&gt;'magenta'});
  my $psm = $psmIO-&gt;next_psm;
  my $svg = $picto-&gt;make_svg($psm);
  print $svg-&gt;xmlify;</code></pre><h2>DESCRIPTION</h2>
<p>A module for generating SVG output of Pictogram display for consensus motifs. This method of representation was describe by Burge and colleagues: (Burge, C.B.,Tuschl, T., Sharp, P.A. in The RNA world II, 525-560, CSHL press, 1999)</p>
<p>This is a simple module that takes in an array of sequences (assuming equal lengths) and calculates relative base frequencies where the height of each letter reflects the frequency of each nucleotide at a given position. It can also plot the information content at each position scaled by the background frequencies of each nucleotide.</p>
<p>It requires the SVG-2.26 or later module by Ronan Oger available at http://www.cpan.org</p>
<p>Recommended viewing of the SVG is the plugin available at Adobe: http://www.adobe.com/svg</p> <h2>FEEDBACK</h2> <h3>Mailing Lists</h3>
<p>User feedback is an integral part of the evolution of this and other Bioperl modules. Send your comments and suggestions preferably to one of the Bioperl mailing lists. Your participation is much appreciated.</p>

<pre>  bioperl-l@bioperl.org                  - General discussion
  http://bioperl.org/wiki/Mailing_lists  - About the mailing lists
</pre> <h3>Reporting Bugs</h3>
<p>Report bugs to the Bioperl bug tracking system to help us keep track the bugs and their resolution. Bug reports can be submitted via the web:</p>

<pre>  http://bugzilla.open-bio.org/
</pre> <h2>AUTHOR - Shawn Hoon</h2>
<p>Email shawnh@fugu-sg.org</p> <h2>APPENDIX</h2>
<p>The rest of the documentation details each of the object methods. Internal methods are usually preceded with a &quot;_&quot;.</p> <h3>new</h3>
<pre> Title   : new
 Usage   : my $picto = Bio::Graphics::Pictogram-&gt;new(-width=&gt;&quot;800&quot;,
                                            -height=&gt;&quot;500&quot;,
                                            -fontsize=&gt;&quot;60&quot;,
                                            -plot_bits=&gt;1,
                                            -background=&gt;{
                                                          'A'=&gt;0.25,
                                                          'C'=&gt;0.18,
                                                          'T'=&gt;0.32,
                                                          'G'=&gt;0.25},
                                            -color=&gt;{'A'=&gt;'red',
                                                      'G'=&gt;'blue',
                                                      'C'=&gt;'green',
                                                      'T'=&gt;'magenta'});
 Function: Constructor for Pictogram Object
 Returns : L&lt;Bio::Graphics::Pictogram&gt;
</pre> <h3>make_svg</h3>
<pre> Title   : make_svg
 Usage   : $picto-&gt;make_svg();
 Function: make the SVG object
 Returns : L&lt;SVG&gt;
 Arguments: A fasta file or array ref of L&lt;Bio::Seq&gt; objects or a L&lt;Bio::Matrix::PSM::SiteMatrixI&gt;
</pre> <h3>fontsize</h3>
<pre> Title   : fontsize
 Usage   : $picto-&gt;fontsize();
 Function: get/set for fontsize
 Returns : int
 Arguments: int
</pre> <h3>color</h3>
<pre> Title   : color
 Usage   : $picto-&gt;color();
 Function: get/set for color
 Returns : a hash reference
 Arguments: a hash  reference
</pre> <h3>svg_obj</h3>
<pre> Title   : svg_obj
 Usage   : $picto-&gt;svg_obj();
 Function: get/set for svg_obj
 Returns : L&lt;SVG&gt;
 Arguments: L&lt;SVG&gt;
</pre> <h3>plot_bits</h3>
<pre> Title   : plot_bits
 Usage   : $picto-&gt;plot_bits();
 Function: get/set for plot_bits to indicate whether to plot
           information content at each base position
 Returns :1/0
 Arguments: 1/0
</pre> <h3>normalize</h3>
<pre> Title   : normalize
 Usage   : $picto-&gt;normalize($newval)
 Function: get/set to make all columns the same height.
           default is to scale height with information
           content.
 Returns : value of normalize (a scalar)
 Args    : on set, new value (a scalar or undef, optional)
</pre> <h3>background</h3>
<pre> Title   : background
 Usage   : $picto-&gt;background();
 Function: get/set for hash reference of nucleodtide bgd frequencies
 Returns : hash reference
 Arguments: hash reference
</pre> <h3>pwm</h3>
<pre> Title   : pwm
 Usage   : $picto-&gt;pwm();
 Function: get/set for pwm
 Returns : int
 Arguments: int
</pre>
