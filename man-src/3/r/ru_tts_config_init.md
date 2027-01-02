---
title: "ru_tts_config_init(3)"
name: "ru_tts_config_init"
section: "3"
letter: "r"
url: "/docs/linux/man/3-ru_tts_config_init/"
description: "ru_tts_transfer – transfer specified Russian text to speech"
---

<p>ru_tts_transfer – transfer specified Russian text to speech</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;ru_tts.h&gt;
typedef int (*ru_tts_callback)(void *buffer, size_t size, void *user_data);
void ru_tts_transfer(ru_tts_conf_t *config, char *text, void *wave_buffer, size_t wave_buffer_size, ru_tts_callback wave_consumer, void *user_data);
void ru_tts_config_init(ru_tts_conf_t *config);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>ru_tts_transfer</b>() function transfers text pointed by <i>text</i> argument into digitized sound in the raw linear signed 8-bit 10 kHz format. The source text should be represented by zero-terminated string containing Russian text in <b>koi8-r</b> charset. Symbols ‘+’ and ‘=’ immediately after a vowel are treated as strong and weak stress sign respectively. The resulting data are fed to the callback function referenced by <i>wave_consumer</i> argument chunk by chunk via buffer specified by <i>wave_buffer</i> and <i>wave_buffer_size</i> arguments. The <i>user_data</i> argument is passed to the callback as a pointer to any additional data specified by user.</p>
<p>Various speech synthesis control options can be passed via <i>ru_tts_conf_t</i> data structure pointed by the <i>config</i> argument that contains the following fields:</p>

<pre>typedef struct {
    int speech_rate;
    int voice_pitch;
    int intonation;
    int general_gap_factor;
    int comma_gap_factor;
    int dot_gap_factor;
    int semicolon_gap_factor;
    int colon_gap_factor;
    int question_gap_factor;
    int exclamation_gap_factor;
    int intonational_gap_factor;
    int flags;
} ru_tts_conf_t;</pre><p>This structure should be initialized by the <b>ru_tts_config_init</b>() function that fills it by the default values.</p>
<p>All numeric values represent a percentage of the corresponding parameter normal level. Initially they are set to 100. Each parameter has its own reasonable value range, but out of range values do not cause any problem since they are treated as the nearest boundary of the acceptable range.</p>
<dl> 
<dt><i>speech_rate</i></dt> 
<dd>Speech rate in percents of the normal level. Reasonable value range is from 20 up to 500.</dd> 
<dt><i>voice_pitch</i></dt> 
<dd>Voice pitch in percents of the normal level. Reasonable value range is from 50 up to 300.</dd> 
<dt><i>intonation</i></dt> 
<dd>Voice pitch variation range. It can vary from 0 (absolutely monotonic speech) up to 140 (a bit more expressive than normal).</dd> 
<dt><i>general_gap_factor</i></dt> 
<dd>Percentage factor applied to all interclause gaps. Its lower boundary is 0 that means no gaps at all. The maximum proportionally depends on the speech rate. On normal rate it is approximately 312.</dd> 
<dt><i>comma_gap_factor</i></dt> 
<dd>Relative duration of the gap implied by comma encountering. Reasonable value range is from 0 up to 750.</dd> 
<dt><i>dot_gap_factor</i></dt> 
<dd>Relative duration of the gap implied by dot encountering. Reasonable value range is from 0 up to 500.</dd> 
<dt><i>semicolon_gap_factor</i></dt> 
<dd>Relative duration of the gap implied by semicolon encountering. Reasonable value range is from 0 up to 600.</dd> 
<dt><i>colon_gap_factor</i></dt> 
<dd>Relative duration of the gap implied by colon encountering. Reasonable value range is from 0 up to 600.</dd> 
<dt><i>question_gap_factor</i></dt> 
<dd>Relative duration of the gap implied by question mark encountering. Reasonable value range is from 0 up to 375.</dd> 
<dt><i>exclamation_gap_factor</i></dt> 
<dd>Relative duration of the gap implied by exclamation mark encountering. Reasonable value range is from 0 up to 300.</dd> 
<dt><i>intonational_gap_factor</i></dt> 
<dd>Relative duration of purely intonational gaps not caused by a punctuation. Reasonable value range is from 0 up to 1000.</dd> 
<dt><i>flags</i></dt> 
<dd>Additional flags. The following flag constants being bitwise-<i>or</i>'d may be used here.</dd> 
<dt><b>DEC_SEP_POINT</b></dt> 
<dd>Treat point inside a number as decimal separator. Initially this flag is set.</dd> 
<dt><b>DEC_SEP_COMMA</b></dt> 
<dd>Treat comma inside a number as decimal separator. Initially this flag is set.</dd> 
<dt><b>USE_ALTERNATIVE_VOICE</b></dt> 
<dd>Use alternative (female) voice instead of the default (male) one. Initially this flag is not set.</dd>
</dl>
<p>It is suggested that the user provided callback function takes further responsibility on the generated data. It may play it immediately or store somewhere or do whatever it is designed for. This function should return 0 in usual circumstances. Non-zero return value causes immediate transfer stop.</p> <h2>AUTHOR</h2>
<p>Igor B. Poretsky &lt;poretsky@mlbox.ru&gt;.</p>
