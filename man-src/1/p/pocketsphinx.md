---
title: "pocketsphinx(1)"
name: "pocketsphinx"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pocketsphinx/"
description: "pocketsphinx – Run speech recognition on audio data"
---

<p>pocketsphinx – Run speech recognition on audio data</p> <h2>SYNOPSIS</h2>
<pre><code>pocketsphinx [ options... ] [ live | single | help | soxflags ] INPUTS...</code></pre><h2>DESCRIPTION</h2>
<p>The ‘pocketsphinx’ command-line program reads single-channel 16-bit PCM audio one or more input files (or ‘-’ to read from standard input), and attempts to recognize speech in it using the default acoustic and language model. The input files can be raw audio, WAV, or NIST Sphere files, though some of these may not be recognized properly. It accepts a large number of options which you probably don't care about, and a <i>command</i> which defaults to ‘live’. The commands are as follows:</p>
<dl> 
<dt><b>help</b></dt> 
<dd>Print a long list of those options you don't care about.</dd> 
<dt><b>config</b></dt> 
<dd>Dump configuration as JSON to standard output (can be loaded with the ‘-config’ option).</dd> 
<dt><b>live</b></dt> 
<dd>Detect speech segments in input files, run recognition on them (using those options you don't care about), and write the results to standard output in line-delimited JSON. I realize this isn't the prettiest format, but it sure beats XML. Each line contains a JSON object with these fields, which have short names to make the lines more readable:</dd>
<dd>&quot;b&quot;: Start time in seconds, from the beginning of the stream</dd> 
 
<dd>&quot;d&quot;: Duration in seconds</dd> 
 
<dd>&quot;p&quot;: Estimated probability of the recognition result, i.e. a number between 0 and 1 which may be used as a confidence score</dd> 
 
<dd>&quot;t&quot;: Full text of recognition result</dd> 
 
<dd>&quot;w&quot;: List of segments (usually words), each of which in turn contains the ‘b’, ‘d’, ‘p’, and ‘t’ fields, for start, end, probability, and the text of the word. In the future we may also support hierarchical results in which case ‘w’ could be present.</dd></dl>
<dl> 
<dt><b>single</b></dt> 
<dd>Recognize the input as a single utterance, and write a JSON object in the same format described above.</dd> 
<dt><b>align</b></dt> 
<dd> <p>Align a single input file (or '-' for standard input) to a word sequence, and write a JSON object in the same format described above. The first positional argument is the input, and all subsequent ones are concatenated to make the text, to avoid surprises if you forget to quote it. You are responsible for normalizing the text to remove punctuation, uppercase, centipedes, etc. For example:</p>  <pre>    pocketsphinx align goforward.wav &quot;go forward ten meters&quot;
    </pre> <p>By default, only word-level alignment is done. To get phone alignments, pass `-phone_align yes` in the flags, e.g.:</p>  <pre>    pocketsphinx -phone_align yes align audio.wav $text
    </pre> <p>To get state-level alignments, pass `-state_align yes` (this automatically enables phone alignment as well):</p>  <pre>    pocketsphinx -state_align yes align audio.wav $text
    </pre> <p>This will make not particularly readable output, but you can use <b>jq</b> (https://stedolan.github.io/jq/) to clean it up. For example, you can get just the word names and start times like this:</p>  <pre>    pocketsphinx align audio.wav $text | jq '.w[]|[.t,.b]'
    </pre> <p>Or you could get the phone names and durations like this:</p>  <pre>    pocketsphinx -phone_align yes align audio.wav $text | jq '.w[]|.w[]|[.t,.d]'
    </pre> <p>There are many, many other possibilities, of course.</p> </dd> 
<dt><b>help</b></dt> 
<dd>Print a usage and help text with a list of possible arguments. You can also get command-specific help by specifying a command after help, for example 'pocketsphinx help align' will show alignment-specific options.</dd> 
<dt><b>help-config</b></dt> 
<dd>Print a long list of all configuration parameters with their descriptions.</dd> 
<dt><b>soxflags</b></dt> 
<dd>Return arguments to ‘sox’ which will create the appropriate input format. Note that because the ‘sox’ command-line is slightly quirky these must always come <i>after</i> the filename or ‘-d’ (which tells ‘sox’ to read from the microphone). You can run live recognition like this:  <pre>    sox -d $(pocketsphinx soxflags) | pocketsphinx -
    </pre> <p>or decode from a file named &quot;audio.mp3&quot; like this:</p>  <pre>    sox audio.mp3 $(pocketsphinx soxflags) | pocketsphinx -
    </pre> </dd>
</dl>
<p>By default only errors are printed to standard error, but if you want more information you can pass ‘-loglevel INFO’. Partial results are not printed, maybe they will be in the future, but don't hold your breath. Force-alignment is likely to be supported soon, however.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-agc</b></dt> 
<dd>Automatic gain control for c0 ('max', 'emax', 'noise', or 'none')</dd> 
<dt><b>-agcthresh</b></dt> 
<dd>Initial threshold for automatic gain control</dd> 
<dt><b>-allphone</b></dt> 
<dd>phoneme decoding with phonetic lm (given here)</dd> 
<dt><b>-allphone_ci</b></dt> 
<dd>Perform phoneme decoding with phonetic lm and context-independent units only</dd> 
<dt><b>-alpha</b></dt> 
<dd>Preemphasis parameter</dd> 
<dt><b>-ascale</b></dt> 
<dd>Inverse of acoustic model scale for confidence score calculation</dd> 
<dt><b>-aw</b></dt> 
<dd>Inverse weight applied to acoustic scores.</dd> 
<dt><b>-backtrace</b></dt> 
<dd>Print results and backtraces to log.</dd> 
<dt><b>-beam</b></dt> 
<dd>Beam width applied to every frame in Viterbi search (smaller values mean wider beam)</dd> 
<dt><b>-bestpath</b></dt> 
<dd>Run bestpath (Dijkstra) search over word lattice (3rd pass)</dd> 
<dt><b>-bestpathlw</b></dt> 
<dd>Language model probability weight for bestpath search</dd> 
<dt><b>-ceplen</b></dt> 
<dd>Number of components in the input feature vector</dd> 
<dt><b>-cmn</b></dt> 
<dd>Cepstral mean normalization scheme ('live', 'batch', or 'none')</dd> 
<dt><b>-cmninit</b></dt> 
<dd>Initial values (comma-separated) for cepstral mean when 'live' is used</dd> 
<dt><b>-compallsen</b></dt> 
<dd>Compute all senone scores in every frame (can be faster when there are many senones)</dd> 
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
<dd>Phone loop probability for keyphrase spotting</dd> 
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
<dt><b>-logbase</b></dt> 
<dd>Base in which all log-likelihoods calculated</dd> 
<dt><b>-logfn</b></dt> 
<dd>to write log messages in</dd> 
<dt><b>-loglevel</b></dt> 
<dd>Minimum level of log messages (DEBUG, INFO, WARN, ERROR)</dd> 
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
<dt><b>-mmap</b></dt> 
<dd>Use memory-mapped I/O (if possible) for model files</dd> 
<dt><b>-ncep</b></dt> 
<dd>Number of cep coefficients</dd> 
<dt><b>-nfft</b></dt> 
<dd>Size of FFT, or 0 to set automatically (recommended)</dd> 
<dt><b>-nfilt</b></dt> 
<dd>Number of filter banks</dd> 
<dt><b>-nwpen</b></dt> 
<dd>New word transition penalty</dd> 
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
<dd>Remove noise using spectral subtraction</dd> 
<dt><b>-round_filters</b></dt> 
<dd>Round mel filter frequencies to DFT points</dd> 
<dt><b>-samprate</b></dt> 
<dd>Sampling rate</dd> 
<dt><b>-seed</b></dt> 
<dd>Seed for random number generator; if less than zero, pick our own</dd> 
<dt><b>-sendump</b></dt> 
<dd>dump (compressed mixture weights) input file</dd> 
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
</dl> <h2>AUTHOR</h2>
<p>Written by numerous people at CMU from 1994 onwards. This manual page by David Huggins-Daines &lt;dhdaines@gmail.com&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright © 1994-2016 Carnegie Mellon University. See the file <i>LICENSE</i> included with this package for more information.</p> <h2>SEE ALSO</h2>
<p><b>pocketsphinx_batch</b>(1), <b>sphinx_fe</b>(1).</p>
