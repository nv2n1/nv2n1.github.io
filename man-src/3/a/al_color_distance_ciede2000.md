---
title: "al_color_distance_ciede2000(3)"
name: "al_color_distance_ciede2000"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_color_distance_ciede2000/"
description: "al_color_distance_ciede2000 – Allegro 5 API"
---

<p>al_color_distance_ciede2000 – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro_color.h&gt;
double al_color_distance_ciede2000(ALLEGRO_COLOR color1,
      ALLEGRO_COLOR color2) {
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>This function computes the CIEDE2000 color difference between two RGB colors. This is a visually uniform color difference, unlike for example the RGB distance.</p>
<p>When using the RGB distance (Euklidean distance between two RGB triplets) there can be color pairs with the same distance, where the colors of one pair appear to be almost the same color, while the colors of the other pair look quite different. This is improved by using the L*a*b* color space which was designed with perceptual uniformity in mind. However it still is not completely uniform. The CIEDE2000 formula contains some additional transformations to fix that.</p>
<p>The returned color distance is roughly in the range 0 (identical color) to 1 (completely different color) - but values greater than one are possible.</p> <p>Note: This function uses al_color_lab(3alleg5) internally which defines the L component to be in the range 0..1 (and not 0..100 as is sometimes seen).</p> <h2>SINCE</h2>
<p>5.2.3</p>
