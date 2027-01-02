---
title: "pocketsphinx_batch(1)"
name: "pocketsphinx_batch"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pocketsphinx_batch/"
description: "pocketsphinx_batch – Run speech recognition in batch mode"
---

<p>pocketsphinx_batch – Run speech recognition in batch mode</p> <h2>SYNOPSIS</h2>
<pre><code>pocketsphinx_batch -ctl ctlfile -cepdir cepdir -cepext .mfc [ options ]...</code></pre><h2>DESCRIPTION</h2>
<p>Run speech recognition over a list of utterances in batchmode. A list of arguments follows:</p>
<dl> 
<dt><b>-adchdr</b></dt> 
<dd>Size of audio file header in bytes (headers are ignored)</dd> 
<dt><b>-adcin</b></dt> 
<dd>Input is raw audio data</dd> 
<dt><b>-agc</b></dt> 
<dd>Automatic gain control for c0 ('max', 'emax', 'noise', or 'none')</dd> 
<dt><b>-agcthresh</b></dt> 
<dd>Initial threshold for automatic gain control</dd> 
<dt><b>-allphone</b></dt> 
<dd>phoneme decoding with phonetic lm</dd> 
<dt><b>-allphone_ci</b></dt> 
<dd>Perform phoneme decoding with phonetic lm and context-independent units only</dd> 
<dt><b>-alpha</b></dt> 
<dd>Preemphasis parameter</dd> 
<dt><b>-argfile</b></dt> 
<dd>file giving extra arguments.</dd> 
<dt><b>-ascale</b></dt> 
<dd>Inverse of acoustic model scale for confidence score calculation</dd> 
<dt><b>-aw</b></dt> 
<dd>Inverse weight applied to acoustic scores.</dd> 
<dt><b>-backtrace</b></dt> 
<dd>Print results and backtraces to log file.</dd> 
<dt><b>-beam</b></dt> 
<dd>Beam width applied to every frame in Viterbi search (smaller values mean wider beam)</dd> 
<dt><b>-bestpath</b></dt> 
<dd>Run bestpath (Dijkstra) search over word lattice (3rd pass)</dd> 
<dt><b>-bestpathlw</b></dt> 
<dd>Language model probability weight for bestpath search</dd> 
<dt><b>-build_outdirs</b></dt> 
<dd>Create missing subdirectories in output directory</dd> 
<dt><b>-cepdir</b></dt> 
<dd>files directory (prefixed to filespecs in control file)</dd> 
<dt><b>-cepext</b></dt> 
<dd>Input files extension (suffixed to filespecs in control file)</dd> 
<dt><b>-ceplen</b></dt> 
<dd>Number of components in the input feature vector</dd> 
<dt><b>-cmn</b></dt> 
<dd>Cepstral mean normalization scheme ('current', 'prior', or 'none')</dd> 
<dt><b>-cmninit</b></dt> 
<dd>Initial values (comma-separated) for cepstral mean when 'prior' is used</dd> 
<dt><b>-compallsen</b></dt> 
<dd>Compute all senone scores in every frame (can be faster when there are many senones)</dd> 
<dt><b>-ctl</b></dt> 
<dd>file listing utterances to be processed</dd> 
<dt><b>-ctlcount</b></dt> 
<dd>No. of utterances to be processed (after skipping <b>-ctloffset</b> entries)</dd> 
<dt><b>-ctlincr</b></dt> 
<dd>Do every Nth line in the control file</dd> 
<dt><b>-ctloffset</b></dt> 
<dd>No. of utterances at the beginning of <b>-ctl</b> file to be skipped</dd> 
<dt><b>-ctm</b></dt> 
<dd>output in CTM file format (may require post-sorting)</dd> 
<dt><b>-debug</b></dt> 
<dd>level for debugging messages</dd> 
<dt><b>-dict</b></dt> 
<dd>pronunciation dictionary (lexicon) input file</dd> 
<dt><b>-dictcase</b></dt> 
<dd>Dictionary is case sensitive (NOTE: case insensitivity applies to ASCII characters only)</dd> 
<dt><b>-dither</b></dt> 
<dd>Add 1/2-bit noise</dd> 
<dt><b>-doublebw</b></dt> 
<dd>Use double bandwidth filters (same center freq)</dd> 
<dt><b>-ds</b></dt> 
<dd>Frame GMM computation downsampling ratio</dd> 
<dt><b>-fdict</b></dt> 
<dd>word pronunciation dictionary input file</dd> 
<dt><b>-feat</b></dt> 
<dd>Feature stream type, depends on the acoustic model</dd> 
<dt><b>-featparams</b></dt> 
<dd>containing feature extraction parameters.</dd> 
<dt><b>-fillprob</b></dt> 
<dd>Filler word transition probability</dd> 
<dt><b>-frate</b></dt> 
<dd>Frame rate</dd> 
<dt><b>-fsg</b></dt> 
<dd>format finite state grammar file</dd> 
<dt><b>-fsgctl</b></dt> 
<dd>file listing FSG file to use for each utterance</dd> 
<dt><b>-fsgdir</b></dt> 
<dd>directory for FSG files</dd> 
<dt><b>-fsgext</b></dt> 
<dd>extension for FSG files (including leading dot)</dd> 
<dt><b>-fsgusealtpron</b></dt> 
<dd>Add alternate pronunciations to FSG</dd> 
<dt><b>-fsgusefiller</b></dt> 
<dd>Insert filler words at each state.</dd> 
<dt><b>-fwdflat</b></dt> 
<dd>Run forward flat-lexicon search over word lattice (2nd pass)</dd> 
<dt><b>-fwdflatbeam</b></dt> 
<dd>Beam width applied to every frame in second-pass flat search</dd> 
<dt><b>-fwdflatefwid</b></dt> 
<dd>Minimum number of end frames for a word to be searched in fwdflat search</dd> 
<dt><b>-fwdflatlw</b></dt> 
<dd>Language model probability weight for flat lexicon (2nd pass) decoding</dd> 
<dt><b>-fwdflatsfwin</b></dt> 
<dd>Window of frames in lattice to search for successor words in fwdflat search</dd> 
<dt><b>-fwdflatwbeam</b></dt> 
<dd>Beam width applied to word exits in second-pass flat search</dd> 
<dt><b>-fwdtree</b></dt> 
<dd>Run forward lexicon-tree search (1st pass)</dd> 
<dt><b>-hmm</b></dt> 
<dd>containing acoustic model files.</dd> 
<dt><b>-hyp</b></dt> 
<dd>output file name</dd> 
<dt><b>-hypseg</b></dt> 
<dd>output with segmentation file name</dd> 
<dt><b>-input_endian</b></dt> 
<dd>Endianness of input data, big or little, ignored if NIST or MS Wav</dd> 
<dt><b>-jsgf</b></dt> 
<dd>grammar file</dd> 
<dt><b>-keyphrase</b></dt> 
<dd>to spot</dd> 
<dt><b>-kws</b></dt> 
<dd>file with keyphrases to spot, one per line</dd> 
<dt><b>-kws_delay</b></dt> 
<dd>Delay to wait for best detection score</dd> 
<dt><b>-kws_plp</b></dt> 
<dd>Phone loop probability for keyword spotting</dd> 
<dt><b>-kws_threshold</b></dt> 
<dd>Threshold for p(hyp)/p(alternatives) ratio</dd> 
<dt><b>-latsize</b></dt> 
<dd>Initial backpointer table size</dd> 
<dt><b>-lda</b></dt> 
<dd>containing transformation matrix to be applied to features (single-stream features only)</dd> 
<dt><b>-ldadim</b></dt> 
<dd>Dimensionality of output of feature transformation (0 to use entire matrix)</dd> 
<dt><b>-lifter</b></dt> 
<dd>Length of sin-curve for liftering, or 0 for no liftering.</dd> 
<dt><b>-lm</b></dt> 
<dd>trigram language model input file</dd> 
<dt><b>-lmctl</b></dt> 
<dd>a set of language model</dd> 
<dt><b>-lmname</b></dt> 
<dd>language model in <b>-lmctl</b> to use by default</dd> 
<dt><b>-lmnamectl</b></dt> 
<dd>file listing LM name to use for each utterance</dd> 
<dt><b>-logbase</b></dt> 
<dd>Base in which all log-likelihoods calculated</dd> 
<dt><b>-logfn</b></dt> 
<dd>to write log messages in</dd> 
<dt><b>-logspec</b></dt> 
<dd>Write out logspectral files instead of cepstra</dd> 
<dt><b>-lowerf</b></dt> 
<dd>Lower edge of filters</dd> 
<dt><b>-lpbeam</b></dt> 
<dd>Beam width applied to last phone in words</dd> 
<dt><b>-lponlybeam</b></dt> 
<dd>Beam width applied to last phone in single-phone words</dd> 
<dt><b>-lw</b></dt> 
<dd>Language model probability weight</dd> 
<dt><b>-maxhmmpf</b></dt> 
<dd>Maximum number of active HMMs to maintain at each frame (or <b>-1</b> for no pruning)</dd> 
<dt><b>-maxwpf</b></dt> 
<dd>Maximum number of distinct word exits at each frame (or <b>-1</b> for no pruning)</dd> 
<dt><b>-mdef</b></dt> 
<dd>definition input file</dd> 
<dt><b>-mean</b></dt> 
<dd>gaussian means input file</dd> 
<dt><b>-mfclogdir</b></dt> 
<dd>to log feature files to</dd> 
<dt><b>-min_endfr</b></dt> 
<dd>Nodes ignored in lattice construction if they persist for fewer than N frames</dd> 
<dt><b>-mixw</b></dt> 
<dd>mixture weights input file (uncompressed)</dd> 
<dt><b>-mixwfloor</b></dt> 
<dd>Senone mixture weights floor (applied to data from <b>-mixw</b> file)</dd> 
<dt><b>-mllr</b></dt> 
<dd>transformation to apply to means and variances</dd> 
<dt><b>-mllrctl</b></dt> 
<dd>file listing MLLR transforms to use for each utterance</dd> 
<dt><b>-mllrdir</b></dt> 
<dd>directory for MLLR transforms</dd> 
<dt><b>-mllrext</b></dt> 
<dd>extension for MLLR transforms (including leading dot)</dd> 
<dt><b>-mmap</b></dt> 
<dd>Use memory-mapped I/O (if possible) for model files</dd> 
<dt><b>-nbest</b></dt> 
<dd>Number of N-best hypotheses to write to <b>-nbestdir</b> (0 for no N-best)</dd> 
<dt><b>-nbestdir</b></dt> 
<dd>for writing N-best hypothesis lists</dd> 
<dt><b>-nbestext</b></dt> 
<dd>Extension for N-best hypothesis list files</dd> 
<dt><b>-ncep</b></dt> 
<dd>Number of cep coefficients</dd> 
<dt><b>-nfft</b></dt> 
<dd>Size of FFT</dd> 
<dt><b>-nfilt</b></dt> 
<dd>Number of filter banks</dd> 
<dt><b>-nwpen</b></dt> 
<dd>New word transition penalty</dd> 
<dt><b>-outlatbeam</b></dt> 
<dd>Minimum posterior probability for output lattice nodes</dd> 
<dt><b>-outlatdir</b></dt> 
<dd>for dumping word lattices</dd> 
<dt><b>-outlatext</b></dt> 
<dd>Filename extension for dumping word lattices</dd> 
<dt><b>-outlatfmt</b></dt> 
<dd>Format for dumping word lattices (s3 or htk)</dd> 
<dt><b>-pbeam</b></dt> 
<dd>Beam width applied to phone transitions</dd> 
<dt><b>-pip</b></dt> 
<dd>Phone insertion penalty</dd> 
<dt><b>-pl_beam</b></dt> 
<dd>Beam width applied to phone loop search for lookahead</dd> 
<dt><b>-pl_pbeam</b></dt> 
<dd>Beam width applied to phone loop transitions for lookahead</dd> 
<dt><b>-pl_pip</b></dt> 
<dd>Phone insertion penalty for phone loop</dd> 
<dt><b>-pl_weight</b></dt> 
<dd>Weight for phoneme lookahead penalties</dd> 
<dt><b>-pl_window</b></dt> 
<dd>Phoneme lookahead window size, in frames</dd> 
<dt><b>-rawlogdir</b></dt> 
<dd>to log raw audio files to</dd> 
<dt><b>-remove_dc</b></dt> 
<dd>Remove DC offset from each frame</dd> 
<dt><b>-remove_noise</b></dt> 
<dd>Remove noise with spectral subtraction in mel-energies</dd> 
<dt><b>-round_filters</b></dt> 
<dd>Round mel filter frequencies to DFT points</dd> 
<dt><b>-samprate</b></dt> 
<dd>Sampling rate</dd> 
<dt><b>-seed</b></dt> 
<dd>Seed for random number generator; if less than zero, pick our own</dd> 
<dt><b>-sendump</b></dt> 
<dd>dump (compressed mixture weights) input file</dd> 
<dt><b>-senin</b></dt> 
<dd>Input is senone score dump files</dd> 
<dt><b>-senlogdir</b></dt> 
<dd>to log senone score files to</dd> 
<dt><b>-senmgau</b></dt> 
<dd>to codebook mapping input file (usually not needed)</dd> 
<dt><b>-silprob</b></dt> 
<dd>Silence word transition probability</dd> 
<dt><b>-smoothspec</b></dt> 
<dd>Write out cepstral-smoothed logspectral files</dd> 
<dt><b>-svspec</b></dt> 
<dd>specification (e.g., 24,0-11/25,12-23/26-38 or 0-12/13-25/26-38)</dd> 
<dt><b>-tmat</b></dt> 
<dd>state transition matrix input file</dd> 
<dt><b>-tmatfloor</b></dt> 
<dd>HMM state transition probability floor (applied to <b>-tmat</b> file)</dd> 
<dt><b>-topn</b></dt> 
<dd>Maximum number of top Gaussians to use in scoring.</dd> 
<dt><b>-topn_beam</b></dt> 
<dd>Beam width used to determine top-N Gaussians (or a list, per-feature)</dd> 
<dt><b>-toprule</b></dt> 
<dd>rule for JSGF (first public rule is default)</dd> 
<dt><b>-transform</b></dt> 
<dd>Which type of transform to use to calculate cepstra (legacy, dct, or htk)</dd> 
<dt><b>-unit_area</b></dt> 
<dd>Normalize mel filters to unit area</dd> 
<dt><b>-upperf</b></dt> 
<dd>Upper edge of filters</dd> 
<dt><b>-uw</b></dt> 
<dd>Unigram weight</dd> 
<dt><b>-var</b></dt> 
<dd>gaussian variances input file</dd> 
<dt><b>-varfloor</b></dt> 
<dd>Mixture gaussian variance floor (applied to data from <b>-var</b> file)</dd> 
<dt><b>-varnorm</b></dt> 
<dd>Variance normalize each utterance (only if CMN == current)</dd> 
<dt><b>-verbose</b></dt> 
<dd>Show input filenames</dd> 
<dt><b>-warp_params</b></dt> 
<dd>defining the warping function</dd> 
<dt><b>-warp_type</b></dt> 
<dd>Warping function type (or shape)</dd> 
<dt><b>-wbeam</b></dt> 
<dd>Beam width applied to word exits</dd> 
<dt><b>-wip</b></dt> 
<dd>Word insertion penalty</dd> 
<dt><b>-wlen</b></dt> 
<dd>Hamming window length</dd>
</dl>
<p>To do batchmode recognition, you will need to specify a control file, using <b>-ctl</b> This is a simple text file containing one entry per line. Each entry is the name of an input file relative to the <b>-cepdir</b> directory, and without the filename extension (which is given in the <b>-cepext</b> argument).</p>
<p>If you are using acoustic feature files as input (see <b>sphinx_fe</b>(1) for information on how to generate these), you can also specify a subpart of a file, using the following format:</p>

<p><b>FILENAME START-FRAME END-FRAME UTTERANCE-ID</b></p> <h2>AUTHOR</h2>
<p>Written by numerous people at CMU from 1994 onwards. This manual page by David Huggins-Daines &lt;dhdaines@gmail.com&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright © 1994-2016 Carnegie Mellon University. See the file <i>LICENSE</i> included with this package for more information.</p> <h2>SEE ALSO</h2>
<p><b>pocketsphinx</b>(1), <b>sphinx_fe</b>(1).</p>
