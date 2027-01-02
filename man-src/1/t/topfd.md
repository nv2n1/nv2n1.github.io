---
title: "topfd(1)"
name: "topfd"
section: "1"
letter: "t"
url: "/docs/linux/man/1-topfd/"
description: "topfd – Top-down mass spectral Feature Detection"
---

<p>topfd - Top-down mass spectral Feature Detection</p> <h2>SYNOPSIS</h2>
<pre><code>topfd [options] spectrum-file-names</code></pre><h2>DESCRIPTION</h2>
<p>TopFD (Top-down mass spectral Feature Detection) is a software tool for top-down spectral deconvolution, which groups top-down mass spectral peaks into isotopomer envelopes and converts isotopomer envelopes to monoisotopic neutral masses. In addition, it extracts proteoform features from MS1 spectra.</p> <dl> 
<dt>1.</dt> 
<dd>Input <p>The input of TopFD is mass spectrometry data files in the mzXML or mzML format. Raw mass spectral data generated from various mass spectrometers can be converted to mzML or mzXML files using msconvert.</p> </dd> 
<dt>2.</dt> 
<dd>Output <p>TopFD outputs two LC/MS feature text files with a file extension &quot;feature&quot;, one LC/MS feature file with a file extension &quot;xml&quot;, and a deconvoluted mass spectral data file for MS/MS spectra in the msalign format with a file extension &quot;msalign&quot;, which is similar to the MGF file format. In addition, TopFD creates two folders containing java scripts files of spectral data for spectral visualization and other files generated in spectral deconvolution. For example, when the input file name is spectra.mzML, the output includes:</p> </dd>
</dl> <ul> <li>spectra_ms1.feature: a feature file containing LC/MS features.</li> <li>spectra_ms2.feature: a feature file containing MS/MS scan IDs and their corresponding LC/MS feature IDs.</li> <li>spectra_feature.xml: a feature file containing LC/MS features in the xml format.</li> <li>spectra_ms2.msalign: a list of deconvoluted MS/MS spectra.</li> <li>spectra_file: a folder containing deconvoluted MS1 spectra and annotations of LC/MS data.</li> <li>spectra_html: a folder containing java script files of MS1 and MS/MS data for spectral visualization.</li>
</ul>
<h2>OPTIONS</h2>
<p>-h [ --help ] Print the help message.</p>
<p>-c [ --max-charge ] &lt;a positive integer&gt; Set the maximum charge state of precursor and fragment ions. The default value is 30.</p>
<p>-m [ --max-mass ] &lt;a positive number&gt; Set the maximum monoisotopic mass of precursor and fragment ions. The default value is 100,000 Dalton.</p>
<p>-e [ --mz-error ] &lt;a positive number&gt; Set the error tolerance of m/z values of spectral peaks. The default value is 0.02 m/z.</p>
<p>-r [ --ms-one-sn-ratio ] &lt;a positive number&gt; Set the signal/noise ratio for MS1 spectra. The default value is 3.</p>
<p>-t [ --ms-two-sn-ratio ] &lt;a positive number&gt; Set the signal/noise ratio for MS/MS spectra. The default value is 1.</p>
<p>-w [ --precursor-window ] &lt;a positive number&gt; Set the precursor isolation window size. The default value is 3.0 m/z.</p>
<p>-o [ --missing-level-one ] Specify that the input file does not contain MS1 spectra.</p> <h2>EXAMPLES</h2> <ul> <li>Deconvolute a centroid data file spectra.mzML and output four files: spectra_ms2.msalign, spectra_ms1.feature, spectra_ms2.feature, spectra_feature.xml. <p>topfd spectra.mzML</p> </li> <li>Deconvolute two centroid data files spectra1.mzML and spectra2.mzML and output three files for each input data file. <p>topfd spectra1.mzML spectra2.mzML</p> </li> <li>Deconvolute all centroid data files in the current folder. <p>topfd *.mzML</p> </li> <li>Deconvolute a centroid data file spectra.mzML that does not contain MS1 spectra. <p>topfd -o spectra.mzML</p> </li> <li>Deconvolute a centroid data file spectra.mzML with a precursor isolation window size 2 m/z. <p>topfd -w 2 spectra.mzML</p> </li> <li>Deconvolute a centroid data file spectra.mzML with a signal/noise ratio 2 for MS1 spectra. <p>topfd -r 2 spectra.mzML</p> </li> <li>Deconvolute a centroid data file spectra.mzML with the following settings: the maximum charge state: 50, the maximum mass: 30,000 Dalton, and the signal/noise ratio for MS/MS spectra: 2. <p>topfd -c 50 -m 30000 -t 2 spectra.mzML</p> </li>
</ul><h2>SEE ALSO</h2> <ul> <li>toppic (1)</li> <li>topmg (1)</li> <li>topdiff (1)</li>
</ul><h2>MAN PAGE PRODUCTION</h2>
<p>This man page was written by Filippo Rusconi &lt;&lt;lopippo@debian.org&gt;&gt;. Material was taken from &lt;http://proteomics.informatics.iupui.edu/software/toppic/manual.html&gt;.</p> <h2>Author</h2>
<p>Filippo Rusconi &lt;lopippo@debian.org&gt; and upstream authors (Dr. Xiaowen Liu's Lab at Indiana University-Purdue University Indianapolis and others)</p> <h2>Copyright</h2>
<p>Filippo Rusconi and Indiana University-Purdue University Indianapolis</p>
