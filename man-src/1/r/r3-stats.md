---
title: "r3.stats(1)"
name: "r3-stats"
section: "1"
letter: "r"
url: "/docs/linux/man/1-r3-stats/"
description: "r3.stats – Generates volume statistics for 3D raster maps."
---

<p><i></i><b>r3.stats</b> - Generates volume statistics for 3D raster maps.</p> <h2>KEYWORDS</h2>
<p>raster3d, statistics, voxel, volume</p> <h2>SYNOPSIS</h2>
<p>r3.stats r3.stats --help r3.stats [-ec] input=name [nsteps=integer] [--help] [--verbose] [--quiet] [--ui]</p><h3>Flags:</h3><dl> 
<dt><b>-e</b></dt> 
<dd>Calculate statistics based on equal value groups</dd> 
<dt><b>-c</b></dt> 
<dd>Only print cell counts</dd> 
<dt><b>--help</b></dt> 
<dd>Print usage summary</dd> 
<dt><b>--verbose</b></dt> 
<dd>Verbose module output</dd> 
<dt><b>--quiet</b></dt> 
<dd>Quiet module output</dd> 
<dt><b>--ui</b></dt> 
<dd>Force launching GUI dialog</dd>
</dl><h3>Parameters:</h3><dl> 
<dt><b>input</b>=<i>name</i> <b>[required]</b></dt> 
<dd>Name of input 3D raster map</dd> 
<dt><b>nsteps</b>=<i>integer</i></dt> 
<dd>Number of subranges to collect stats from <br/> Default: <i>20</i></dd>
</dl><h2>DESCRIPTION</h2>
<p><i>r3.stats</i> calculates volume statistics for 3D raster maps. Volumes are created on base of value subranges or groups of equal values. The default number of subranges is 20 and can vary from 1 to infinite. Larger number of subranges will result in larger memory consumption. The volumes are calculated in qubic meters. Null values are marked with &quot;*&quot;. If the flag <i>-e</i> is set, the number of subranges will be ignored.</p> <h2>NOTES</h2>
<p>As with most GRASS 3D raster map modules, <i>r3.stats</i> operates on the cell array defined by the current 3D region settings, not the original extent and resolution of the input map. See <i>g.region</i>.</p>
<p>The region setting will not effect the memory consumption of this module. The number of subranges in case of value range calculation or the number of equal value groups effect the memory consumption and the calculation time. The user can expect a huge time consumption to calculate the equal value groups (flag <i>-e</i>) if large region settings occur for maps which have many equal value groups (&gt; 100000).</p> <h2>EXAMPLES</h2> <h3>Lausanne FOSS4G 2006 3D demo dataset example</h3>
<p>The 3D raster map <i>geology</i> has three values. Each value represents a specific geological layer, clay = 1, sand = 2 and bedrock = 3. To calculate the volume of each geological layer, we can use the flag <i>-e</i> to group equal values into single volumes. <i>r3.stats geology -e</i> will produce the following output:</p>

<pre>  num   |        value       |     volume    |   perc  |    count
      1             1.000000   300822000.000   50.13700        50137
      2             2.000000   101400000.000   16.90000        16900
      3             3.000000   197778000.000   32.96300        32963
      4                    *           0.000   0.00000            0
Number of groups with equal values: 3
Sum of non Null cells:
        Volume = 600000000.000
        Percentage = 100.000
        Count = 100000
Sum of all cells:
        Volume = 600000000.000
        Percentage = 100.000
        Count = 100000
</pre> <h3>Generic example</h3>
<pre>#create a small 3D region
g.region n=1000 s=0 e=2000 w=0 t=300 b=0 res3=100
#create a raster3D map with row() and null values
r3.mapcalc &quot;volmap = if(row() == 5, null(), row())&quot;
#run r3.stats with a subrange of 10
r3.stats input=volmap nsteps=10
#the result should look like this
 num   | minimum &lt;= value   | value &lt; maximum    |     volume    |   perc  | cell count
      1          1.000000000          1.900000000    60000000.000   10.00000           60
      2          1.900000000          2.800000000    60000000.000   10.00000           60
      3          2.800000000          3.700000000    60000000.000   10.00000           60
      4          3.700000000          4.600000000    60000000.000   10.00000           60
      5          4.600000000          5.500000000           0.000   0.00000            0
      6          5.500000000          6.400000000    60000000.000   10.00000           60
      7          6.400000000          7.300000000    60000000.000   10.00000           60
      8          7.300000000          8.200000000    60000000.000   10.00000           60
      9          8.200000000          9.100000000    60000000.000   10.00000           60
     10          9.100000000         10.000000001    60000000.000   10.00000           60
     11                    *                    *    60000000.000   10.00000           60
Sum of non Null cells:
        Volume = 540000000.000
        Percentage =  90.000
        Cell count = 540
Sum of all cells:
        Volume = 600000000.000
        Percentage = 100.000
        Cell count = 600
</pre> <h2>SEE ALSO</h2>
<p><i></i> <i>g.region,</i> <i>r3.univar,</i> <i>r.stats,</i> <i>r.statistics,</i> <i>v.univar</i> <i></i></p> <h2>AUTHOR</h2>
<p>Sören Gebbert</p> <h2>SOURCE CODE</h2>
<p>Available at: r3.stats source code (history)</p>
<p>Latest change: Friday Feb 07 19:16:09 2025 in commit: a82a39f673b97fafcfce1604dc3e6015cb96487a</p>
<p>Main index | 3D raster index | Topics index | Keywords index | Graphical index | Full index</p>
<p>© 2003-2026 GRASS Development Team, GRASS 8.5.0 Reference Manual</p>
