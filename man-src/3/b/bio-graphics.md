---
title: "Bio::Graphics(3)"
name: "bio-graphics"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-graphics/"
description: "Bio::Graphics – Generate GD images of Bio::Seq objects"
---

<p>Bio::Graphics – Generate GD images of Bio::Seq objects</p> <h2>SYNOPSIS</h2>
<pre><code> # This script generates a PNG picture of a 10K region containing a
 # set of red features and a set of blue features. Call it like this:
 #         red_and_blue.pl &gt; redblue.png
 # you can now view the picture with your favorite image application
 # This script parses a GenBank or EMBL file named on the command
 # line and produces a PNG rendering of it.  Call it like this:
 # render.pl my_file.embl | display -
 use strict;
 use Bio::Graphics;
 use Bio::SeqFeature::Generic;
 use Bio::SeqIO;
 my $file = shift                       or die "provide a sequence file as the argument";
 my $io = Bio::SeqIO-&gt;new(-file=&gt;$file) or die "could not create Bio::SeqIO";
 my $seq = $io-&gt;next_seq                or die "could not find a sequence in the file";
 my @features = $seq-&gt;all_SeqFeatures;
 # sort features by their primary tags
 my %sorted_features;
 for my $f (@features) {
   my $tag = $f-&gt;primary_tag;
   push @{$sorted_features{$tag}},$f;
 }
 my $wholeseq = Bio::SeqFeature::Generic-&gt;new(-start=&gt;1,-end=&gt;$seq-&gt;length);
 my $panel = Bio::Graphics::Panel-&gt;new(
                                      -length    =&gt; $seq-&gt;length,
                                      -key_style =&gt; 'between',
                                      -width     =&gt; 800,
                                      -pad_left  =&gt; 10,
                                      -pad_right =&gt; 10,
                                      );
 $panel-&gt;add_track($wholeseq,
                  -glyph =&gt; 'arrow',
                  -bump =&gt; 0,
                  -double=&gt;1,
                  -tick =&gt; 2);
 $panel-&gt;add_track($wholeseq,
                  -glyph  =&gt; 'generic',
                  -bgcolor =&gt; 'blue',
                  -label  =&gt; 1,
                 );
 # general case
 my @colors = qw(cyan orange blue purple green chartreuse magenta yellow aqua);
 my $idx    = 0;
 for my $tag (sort keys %sorted_features) {
   my $features = $sorted_features{$tag};
   $panel-&gt;add_track($features,
                    -glyph    =&gt;  'generic',
                    -bgcolor  =&gt;  $colors[$idx++ % @colors],
                    -fgcolor  =&gt; 'black',
                    -font2color =&gt; 'red',
                    -key      =&gt; "${tag}s",
                    -bump     =&gt; +1,
                    -height   =&gt; 8,
                    -label    =&gt; 1,
                    -description =&gt; 1,
                   );
 }
 print $panel-&gt;png;
 exit 0;</code></pre><h2>DESCRIPTION</h2>
<p>Please see Bio::Graphics::Panel for the full interface. Also try the script glyph_help.pl for quick help on glyphs and their options.</p> <h2>SEE ALSO</h2>
<p>Bio::Graphics::Panel, Bio::Graphics::Glyph, Bio::SeqI, Bio::SeqFeatureI, Bio::Das, Bio::DB::GFF::Feature, Ace::Sequence, GD glyph_help.pl</p> <h2>FEEDBACK</h2> <h3>Mailing Lists</h3>
<p>User feedback is an integral part of the evolution of this and other Bioperl modules. Send your comments and suggestions preferably to the Bioperl mailing list. Your participation is much appreciated.</p>

<pre>  bioperl-l@bioperl.org                  - General discussion
  http://bioperl.org/wiki/Mailing_lists  - About the mailing lists
</pre> <h3>Reporting Bugs</h3>
<p>Report bugs to the Bioperl bug tracking system to help us keep track of the bugs and their resolution. Bug reports can be submitted via the web:</p>

<pre>  http://bugzilla.open-bio.org/
</pre> <h2>AUTHOR</h2>
<p>Lincoln Stein &lt;lstein@cshl.org&gt;.</p>
<p>Copyright (c) 2001 Cold Spring Harbor Laboratory</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself. See DISCLAIMER.txt for disclaimers of warranty.</p>
