---
title: "Math::GSL::Rstat(3)"
name: "math-gsl-rstat"
section: "3"
letter: "m"
url: "/docs/linux/man/3-math-gsl-rstat/"
description: "Math::GSL::Rstat – Running Statistical functions"
---

<p>Math::GSL::Rstat – Running Statistical functions</p> <h2>SYNOPSIS</h2>
<pre><code>    use Math::GSL::Rstat qw /:all/;
    my @data = (17.2, 18.1, 16.5, 18.3, 12.6);
    map { gsl_rstat_add( $_, $rstat) } @data;
    my $rstat    = gsl_rstat_alloc();
    my $mean     = gsl_rstat_mean($rstat);
    my $variance = gsl_rstat_variance($rstat);
    my $largest  = gsl_rstat_max($rstat);
    my $smallest = gsl_rstat_min($rstat);
    my $sd       = gsl_rstat_sd($rstat);
    my $rms      = gsl_rstat_rms($rstat);
    my $sd_mean  = gsl_rstat_sd_mean($rstat);
    my $median   = gsl_rstat_median($rstat);
    my $skew     = gsl_rstat_skew($rstat);
    my $kurtosis = gsl_rstat_kurtosis($rstat);
    my $n        = gsl_rstat_n($rstat);</code></pre><h2>DESCRIPTION</h2>
<p>NOTE: This module requires GSL 2.0 or higher.</p>
<p>For more information on the functions, we refer you to the GSL official documentation: &lt;http://www.gnu.org/software/gsl/manual/html_node/&gt;</p> <h2>AUTHORS</h2>
<p>Jonathan &quot;Duke&quot; Leto &lt;jonathan@leto.net&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright (C) 2008-2024 Jonathan &quot;Duke&quot; Leto</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
