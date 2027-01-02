---
title: "farbfeld(5)"
name: "farbfeld"
section: "5"
letter: "f"
url: "/docs/linux/man/5-farbfeld/"
description: "farbfeld – suckless image format"
---

<p><code>farbfeld</code> – suckless image format</p> <h2>DESCRIPTION</h2>
<p><code>farbfeld</code> is a <i>lossless</i> image format which is easy to parse, pipe and compress. It has the following format:</p> <pre>BYTES    DESCRIPTION
8        &quot;farbfeld&quot; magic value
4        32-Bit BE unsigned integer (width)
4        32-Bit BE unsigned integer (height)
[2222]   4*16-Bit BE unsigned integers [RGBA] / pixel, row-major</pre> <p>The RGB-data should be sRGB for best interoperability and not alpha-premultiplied.</p> <h2>USAGE</h2>
<p><code>farbfeld</code> provides the tools 2ff(1), jpg2ff(1), png2ff(1) and ff2jpg(1), ff2pam(1), ff2png(1), ff2ppm(1) to <i>convert</i> to and from farbfeld images respectively.</p>
<p><a href="/docs/linux/man/1-bzip2/">bzip2</a>(1) is recommended for <i>compression</i>, giving results comparable with PNG for photographs and much better results for other image types.</p>
<p>The <i>file extension</i> is &quot;.ff&quot; and compression extensions shall be appended (e.g. &quot;.ff.bz2&quot;).</p> <h2>MOTIVATION</h2>
<p><code>farbfeld</code> was created because the author was not satisfied with the boilerplate and inherent complexity involved in handling common image formats (PNG, JPEG, GIF,...), having to rely on bloated libraries while not being able to focus on the task at hand for a given image processing problem.</p> <h2>EXAMPLES</h2>
<p>The following code listing <i>invert.c</i> is a ready-to-use color inverter with all necessary error handling and reporting. This program can be integrated into a farbfeld pipeline as follows:</p>
<p>$ png2ff &lt; image.png | invert | ff2png &gt; image-inverted.png</p>
<p>It shall be noted here that due to the simplicity of the format no external libraries are needed to handle the farbfeld image data. The 0BSD-License gives you the freedom to throw away the license block and just use the code as you wish. Happy hacking!</p> <pre>/*
 * 0BSD-License
 *
 * (c) 2017 Laslo Hunhold &lt;dev@frign.de&gt;
 *
 * Permission to use, copy, modify, and/or distribute this software for
 * any purpose with or without fee is hereby granted.
 *
 * THE SOFTWARE IS PROVIDED &quot;AS IS&quot; AND THE AUTHOR DISCLAIMS ALL
 * WARRANTIES WITH REGARD TO THIS SOFTWARE INCLUDING ALL IMPLIED
 * WARRANTIES OF MERCHANTABILITY AND FITNESS. IN NO EVENT SHALL THE
 * AUTHOR BE LIABLE FOR ANY SPECIAL, DIRECT, INDIRECT, OR CONSEQUENTIAL
 * DAMAGES OR ANY DAMAGES WHATSOEVER RESULTING FROM LOSS OF USE, DATA OR
 * PROFITS, WHETHER IN AN ACTION OF CONTRACT, NEGLIGENCE OR OTHER
 * TORTIOUS ACTION, ARISING OUT OF OR IN CONNECTION WITH THE USE OR
 * PERFORMANCE OF THIS SOFTWARE.
 */
#include &lt;arpa/inet.h&gt;

#include &lt;errno.h&gt;
#include &lt;stdint.h&gt;
#include &lt;stdio.h&gt;
#include &lt;string.h&gt;

#define LEN(x) (sizeof (x) / sizeof *(x))

static void
invert(uint16_t rgba[4])
{
	rgba[0] = UINT16_MAX - rgba[0];
	rgba[1] = UINT16_MAX - rgba[1];
	rgba[2] = UINT16_MAX - rgba[2];
}

int
main(int argc, char *argv[])
{
	uint32_t hdr[4], width, height, i, j, k;
	uint16_t rgba[4];

	/* arguments */
	if (argc != 1) {
		fprintf(stderr, &quot;usage: %s\n&quot;, argv[0]);
		return 1;
	}

	/* read header */
	if (fread(hdr, sizeof(*hdr), LEN(hdr), stdin) != LEN(hdr)) {
		goto readerr;
	}
	if (memcmp(&quot;farbfeld&quot;, hdr, sizeof(&quot;farbfeld&quot;) - 1)) {
		fprintf(stderr, &quot;%s: invalid magic value\n&quot;, argv[0]);
		return 1;
	}
	width = ntohl(hdr[2]);
	height = ntohl(hdr[3]);

	/* write data */
	if (fwrite(hdr, sizeof(*hdr), LEN(hdr), stdout) != 4) {
		goto writerr;
	}

	for (i = 0; i &lt; height; i++) {
		for (j = 0; j &lt; width; j++) {
			if (fread(rgba, sizeof(*rgba), LEN(rgba),
			          stdin) != LEN(rgba)) {
				goto readerr;
			}
			for (k = 0; k &lt; 4; k++) {
				rgba[k] = ntohs(rgba[k]);
			}

			invert(rgba);

			for (k = 0; k &lt; 4; k++) {
				rgba[k] = htons(rgba[k]);
			}
			if (fwrite(rgba, sizeof(*rgba), LEN(rgba),
			           stdout) != LEN(rgba)) {
				goto writerr;
			}
		}
	}

	/* clean up */
	if (fclose(stdout)) {
		fprintf(stderr, &quot;%s: fclose: %s\n&quot;, argv[0],
		        strerror(errno));
		return 1;
	}

	return 0;
readerr:
	fprintf(stderr, &quot;%s: fread: Unexpected EOF\n&quot;, argv[0]);
	return 1;
writerr:
	fprintf(stderr, &quot;%s: fwrite: %s\n&quot;, argv[0], strerror(errno));
	return 1;
}</pre> <h2>SEE ALSO</h2>
<p>2ff(1), ff2jpg(1), ff2pam(1), ff2png(1), ff2ppm(1), jpg2ff(1), png2ff(1)</p> <h2>AUTHORS</h2>
<p>Laslo Hunhold &lt;<a href="mailto:dev@frign.de">dev@frign.de</a>&gt;</p>
