---
title: "i.band.library(1)"
name: "i-band-library"
section: "1"
letter: "i"
url: "/docs/linux/man/1-i-band-library/"
description: "i.band.library – Prints available semantic label information used for multispectral data."
---

<p><i></i><b>i.band.library</b> - Prints available semantic label information used for multispectral data.</p> <h2>KEYWORDS</h2>
<p>general, imagery, semantic label, image collections</p> <h2>SYNOPSIS</h2>
<p>i.band.library i.band.library --help i.band.library [-e] [pattern=string] [operation=string] [--help] [--verbose] [--quiet] [--ui]</p><h3>Flags:</h3><dl> 
<dt><b>-e</b></dt> 
<dd>Print extended metadata information</dd> 
<dt><b>--help</b></dt> 
<dd>Print usage summary</dd> 
<dt><b>--verbose</b></dt> 
<dd>Verbose module output</dd> 
<dt><b>--quiet</b></dt> 
<dd>Quiet module output</dd> 
<dt><b>--ui</b></dt> 
<dd>Force launching GUI dialog</dd>
</dl><h3>Parameters:</h3><dl> 
<dt><b>pattern</b>=<i>string</i></dt> 
<dd>Semantic label search pattern (examples: L, S2, .*_2, S2_1)</dd> 
<dt><b>operation</b>=<i>string</i></dt> 
<dd>Operation to be performed <br/> Options: <i>print</i> <br/> Default: <i>print</i></dd>
</dl><h2>DESCRIPTION</h2>
<p><i>i.band.library</i> prints available band information of multispectral data defined by GRASS. The following multispectral sensors are supported by default (other band reference registry files can be added, see below):</p>
<p>Generic multispectral system:</p> <ul> <li>gen_r Visible red</li> <li>gen_g Visible green</li> <li>gen_b Visible blue</li> <li>gen_pan Visible panchromatic</li> <li>gen_nir Near infrared</li>
</ul> <p>Landsat-5:</p> <ul> <li>L5_1 Visible (Blue)</li> <li>L5_2 Visible (Green)</li> <li>L5_3 Visible (Red)</li> <li>L5_4 Near-Infrared</li> <li>L5_5 Short-wave infrared</li> <li>L5_6 Thermal</li> <li>L5_7 Short-wave infrared</li>
</ul> <p>Landsat-7:</p> <ul> <li>L7_1 Visible (Blue)</li> <li>L7_2 Visible (Green)</li> <li>L7_3 Visible (Red)</li> <li>L7_4 Near-Infrared</li> <li>L7_5 Near-Infrared</li> <li>L7_6 Thermal</li> <li>L7_7 Mid-Infrared</li> <li>L7_8 Panchromatic</li>
</ul> <p>Landsat-8:</p> <ul> <li>L8_1 Visible (Coastal/Aerosol)</li> <li>L8_2 Visible (Blue)</li> <li>L8_3 Visible (Green)</li> <li>L8_4 Visible (Red)</li> <li>L8_5 Near-Infrared</li> <li>L8_6 SWIR 1</li> <li>L8_7 SWIR 2</li> <li>L8_8 Panchromatic</li> <li>L8_9 Cirrus</li> <li>L8_10 TIRS 1</li> <li>L8_11 TIRS 1</li>
</ul> <p>Sentinel-2:</p> <ul> <li>S2_1 Visible (Coastal/Aerosol)</li> <li>S2_2 Visible (Blue)</li> <li>S2_3 Visible (Green)</li> <li>S2_4 Visible (Red)</li> <li>S2_5 Vegetation Red Edge 1</li> <li>S2_6 Vegetation Red Edge 2</li> <li>S2_7 Vegetation Red Edge 3</li> <li>S2_8 Near-Infrared</li> <li>S2_8A Narrow Near-Infrared</li> <li>S2_9 Water vapour</li> <li>S2_10 SWIR - Cirrus</li> <li>S2_11 SWIR 1</li> <li>S2_12 SWIR 2</li>
</ul> <p>Band references to be printed can be filtered by a search pattern (or fully defined band reference identifier) which can be specified by <b>pattern</b> option. For pattern syntax see Python regular expression operations documentation. By default, <i>i.band.library</i> prints all available band references.</p>
<p>Extended metadata (central wavelength, spatial resolution, etc.) is printed only when the <b>-e</b> flag is given.</p> <h2>Band reference and semantic label relation</h2>
<p>Band references are a special case (a subset) of semantic labels. Any string can be a semantic label but strings identifying specific remote sensing platform bands (=band references) can have additional metadata managed by <i>i.band.library</i>. Specific band reference can be assigned to a raster map as a semantic label by <i>r.semantic.label</i> or <i>r.support</i> modules.</p> <h2>NOTES</h2>
<p>Semantic label concept is supported by temporal GRASS modules, see <i>t.register</i>, <i>t.rast.list</i>, <i>t.info</i> and <i>t.rast.mapcalc</i> modules for examples.</p> <h3>Image collections</h3>
<p>Image collections are the common data type to reference time series of multi band data. It is used in many frameworks (see Google Earth Engine API for example) to address multi spectral satellite images series. GRASS supports a multi-band raster layer approach basically with the imagery group concept (<i>i.group</i>). A new semantic label concept is designed in order to support image collections in GRASS.</p> <h3>Band reference registry files</h3>
<p>Band reference information is stored in JSON files with a pre-defined internal data structure. A minimalistic example is shown below. <br/>
</p>
<pre>{
    &quot;Sentinel2&quot;: {
        &quot;description&quot;: &quot;The Sentinel-2 A/B bands&quot;,
        &quot;shortcut&quot;: &quot;S2&quot;,
        &quot;instruments&quot;: &quot;MultiSpectral Instrument (MSI) optical and infrared&quot;,
        &quot;launched&quot;: &quot;23 June 2015 (A); 07 March 2017 (B)&quot;,
        &quot;source&quot;: &quot;https://sentinel.esa.int/web/sentinel/missions/sentinel-2&quot;,
        &quot;bands&quot;: {
            &quot;1&quot;: {
                &quot;Sentinel 2A&quot; : {
                    &quot;central wavelength (nm)&quot;: 443.9,
                    &quot;bandwidth (nm)&quot;: 27
                },
                &quot;Sentinel 2B&quot; : {
                    &quot;central wavelength (nm)&quot;: 442.3,
                    &quot;bandwidth (nm)&quot;: 45
                },
                &quot;spatial resolution (meters)&quot;: 60,
                &quot;tag&quot;: &quot;Visible (Coastal/Aerosol)&quot;
            },
            &quot;2&quot;: {
                &quot;Sentinel 2A&quot; : {
                    &quot;central wavelength (nm)&quot;: 496.6,
                    &quot;bandwidth (nm)&quot;: 98
                },
                &quot;Sentinel 2B&quot; : {
                    &quot;central wavelength (nm)&quot;: 492.1,
                    &quot;bandwidth (nm)&quot;: 98
                },
                &quot;spatial resolution (meters)&quot;: 10,
                &quot;tag&quot;: &quot;Visible (Blue)&quot;
            }
        }
    }
}
</pre>
<p>Each series starts with an unique identifier (&quot;Sentinel2&quot; in example above). Required attributes are only two: a shortcut and bands. Note that a <i>shortcut</i> must be unique in all band reference registry files. Number of other attributes is not defined or even limited (in example above only description and instruments attributes are defined). List of bands is defined by a bands attribute. Each band is defined by an identifier (&quot;1&quot;, &quot;2&quot; in example above). List of attributes describing each band is not pre-defined or limited. In example above each band is described by a central wavelength (nm), bandwidth (nm), and a tag.</p>
<p>Band reference identifier defined by <b>pattern</b> option is given by a <i>shortcut</i> in order to print band reference information for whole series or by specific <i>shortcut</i>_<i>band</i> identifier.</p>
<p>System-defined registry files are located in GRASS installation directory ($GISBASE/etc/i.band.library). Note that currently <i>i.band.library</i> allows managing only system-defined registry files. Support for user-defined registry files is planned to be implemented, see KNOWN ISSUES section for details.</p> <h2>EXAMPLES</h2> <h3>Print all available band references</h3>
<pre>i.band.library
S2_1 Visible (Coastal/Aerosol)
S2_2 Visible (Blue)
...
L7_1 Visible (Blue)
L7_2 Visible (Green)
...
L8_1 Visible (Coastal/Aerosol)
L8_2 Visible (Blue)
...
</pre>
<p>The module prints band reference and related tag if defined.</p> <h3>Filter band references by a shortcut</h3>
<p>Only band identifiers related to Sentinel-2 satellite will be printed. <br/>
</p>
<pre>i.band.library pattern=S2
S2_1 Visible (Coastal/Aerosol)
...
S2_12 SWIR 2
</pre> <h3>Filter band references by a regular expression</h3>
<p>Print all available 2nd bands: <br/>
</p>
<pre>i.band.library pattern=.*_2
S2_2 Visible (Blue)
L7_2 Visible (Green)
L8_2 Visible (Blue)
...
</pre> <h3>Print extended metadata for specified band identifier</h3>
<p>Extended metadata related to the first band of Sentinel-2 satellite will be printed. <br/>
</p>
<pre>i.band.library -e pattern=S2_1
description: The Sentinel-2 A/B bands
shortcut: S2
instruments: MultiSpectral Instrument (MSI) optical and infrared
launched: 23 June 2015 (A); 07 March 2017 (B)
source: https://sentinel.esa.int/web/sentinel/missions/sentinel-2
    band: 1
        Sentinel 2A:
                central wavelength (nm): 443.9
                bandwidth (nm): 27
        Sentinel 2B:
                central wavelength (nm): 442.3
                bandwidth (nm): 45
        spatial resolution (meters): 60
        tag: Visible (Coastal/Aerosol)
</pre> <h2>KNOWN ISSUES</h2>
<p><i>i.band.library</i> has currently <b>very limited functionality</b>. Only system-defined band references are supported. The final implementation will support managing (add, modify, delete) user-defined band references.</p>
<p>Only very limited number of band references is currently defined, namely Sentinel-2, Landsat7, and Landsat8 satellites. This will be improved in the near future.</p> <h2>REFERENCES</h2> <dl> 
<dt>•</dt> 
<dd>Google Earth Engine API</dd>
</dl> <h2>SEE ALSO</h2>
<p><i></i> <i>r.semantic.label,</i> <i>r.info</i> <i></i></p> <h2>AUTHORS</h2>
<p>Martin Landa <br/> Development sponsored by mundialis GmbH &amp; Co. KG (for the openEO EU H2020 grant 776242)</p> <h2>SOURCE CODE</h2>
<p>Available at: i.band.library source code (history)</p>
<p>Latest change: Friday Aug 08 09:39:19 2025 in commit: ed72c71d8580e872cd6fd345c84a15c324764465</p>
<p>Main index | Imagery index | Topics index | Keywords index | Graphical index | Full index</p>
<p>© 2003-2026 GRASS Development Team, GRASS 8.5.0 Reference Manual</p>
