---
title: "ts_read_raw_mt(3)"
name: "ts_read_raw_mt"
section: "3"
letter: "t"
url: "/docs/linux/man/3-ts_read_raw_mt/"
description: "ts_read, ts_read_raw, ts_read_mt, ts_read_raw_mt – read tslib touch samples"
---

<p>ts_read, ts_read_raw, ts_read_mt, ts_read_raw_mt – read tslib touch samples</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;tslib.h&gt;
int ts_read(struct tsdev *dev, struct ts_sample *samp, int nr);
int ts_read_raw(struct tsdev *dev, struct ts_sample *samp, int nr);
int ts_read_mt(struct tsdev *dev, struct ts_sample_mt **samp, int slots, int nr);
int ts_read_raw_mt(struct tsdev *dev, struct ts_sample_mt **samp, int slots, int nr);</code></pre><h2>DESCRIPTION</h2>
<p><b>ts_read</b>() reads <b>nr</b> input samples with tslib's filters applied. <b>struct ts_sample</b> is define as follows:</p>
<pre>struct ts_sample {
        int             x;
        int             y;
        unsigned int    pressure;
        struct timeval  tv;
};</pre>
<p><b>ts_read_mt()</b> reads <b>nr</b> * <b>slots</b> input samples with tslib's filters applied. <b>struct ts_sample_mt</b> is defined as follows:</p>
<pre>struct ts_sample_mt {
        /* most recent ABS_MT_* event codes.
         * see linux/input.h for descriptions */
        int             x;
        int             y;
        unsigned int    pressure;
        int             slot;
        int             tracking_id;
        int             tool_type;
        int             tool_x;
        int             tool_y;
        unsigned int    touch_major;
        unsigned int    width_major;
        unsigned int    touch_minor;
        unsigned int    width_minor;
        int             orientation;
        int             distance;
        int             blob_id;
        struct timeval  tv;
        /* BTN_TOUCH state */
        short           pen_down;
        /* the TSLIB_MT_VALID bit is set in valid if this sample
         * contains new data;
	 * valid is set to 0 otherwise */
        short           valid;
};</pre>
<p>The user has to provide the amount of memory described in <b>nr</b> and <b>slots</b> to hold them.</p>
<p><b>ts_read_raw</b>() and <b>ts_read_raw_mt</b>() do the same thing without tslib's filters applied.</p>
 <h2>RETURN VALUE</h2>
<p>The number of actually read samples is returned. Especially when opened in non-blocking mode, see <b>ts_setup()</b> , that can be less than requested in the call. On failure, a negative error number is returned.</p>
 <h2>EXAMPLE</h2>
<p>The following program continuously reads tslib multitouch input samples and prints slot and position values to stdout as the touch screen is touched.</p>

<pre>#include &lt;stdio.h&gt;
#include &lt;stdlib.h&gt;
#include &lt;fcntl.h&gt;
#include &lt;tslib.h&gt;
#define READ_SAMPLES 1
#define MAX_SLOTS 5
int main(int argc, char **argv)
{
        struct tsdev *ts;
        struct ts_sample_mt **samp_mt = NULL;
        int i, j;
        int ret;
        ts = ts_setup(NULL, 0);
        if (!ts)
                return -1;
        samp_mt = malloc(READ_SAMPLES * sizeof(struct ts_sample_mt **));
        if (!samp_mt)
                return -1;
        for (i = 0; i &lt; READ_SAMPLES; i++) {
                samp_mt[i] = calloc(MAX_SLOTS, sizeof(struct ts_sample_mt));
                if (!samp_mt[i])
                        return -1;
        }
        while(1) {
                ret = ts_read_mt(ts, samp_mt, MAX_SLOTS, READ_SAMPLES);
                for (i = 0; i &lt; ret; i++) {
                        printf(&quot;sample nr %d0, i);
                        for (j = 0; i &lt; MAX_SLOTS; j++) {
                                if (!(samp_mt[i][j].valid &amp; TSLIB_MT_VALID))
                                        continue;
                                printf(&quot;slot %d: X:%d Y: %d0,
                                       samp_mt[i][j].slot,
                                       samp_mt[i][j].x,
                                       samp_mt[i][j].y);
                        }
                }
        }
}</pre> <h2>SEE ALSO</h2>
<p><b>ts_setup</b>(3), <b>ts_config</b>(3), <b>ts_open</b>(3), <b>ts_close</b>(3), <b>ts.conf</b>(5)</p>
