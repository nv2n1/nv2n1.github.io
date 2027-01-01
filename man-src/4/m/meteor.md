---
title: "meteor(4)"
name: "meteor"
section: "4"
letter: "m"
url: "/docs/linux/man/4-meteor/"
description: "meteor – video capture driver interface"
---

<p><code>meteor</code> – video capture driver interface</p> <h2>DESCRIPTION</h2>
<p>The <code>meteor</code> driver defined a video capture interface. The <code>meteor</code> driver is no longer in the tree, but other devices support this interface so the interface portion is documented here.</p> <h3>Meteor Capture Modes</h3>
<p>The <code>meteor</code> capture driver has three modes of capture operation.</p>
<ol> <li>Conventional <a href="/docs/linux/man/2-read/">read</a>(2) interface. <p>This mode is the easiest and slowest to use. This mode is great for capturing a single field at little programming cost.</p> <p>In this mode, the user opens the device, sets the capture mode and size (see: <code>METEORSETGEO</code> <a href="/docs/linux/man/2-ioctl/">ioctl</a>(2) call), and uses the <a href="/docs/linux/man/2-read/">read</a>(2) system call to load the data into a buffer.</p> <p>meteor_read.c; read 400x300 RGB24 into a viewable PPM file</p> <pre>#include &lt;sys/fcntl.h&gt;
#include &lt;machine/ioctl_meteor.h&gt;

extern int errno;
#define ROWS 300
#define COLS 400
#define SIZE (ROWS * COLS * 4)
main()
{
	struct meteor_geomet geo;
	char buf[SIZE],b[4],header[16],*p;
	int i,o,c;

	if ((i = open(&quot;/dev/meteor0&quot;, O_RDONLY)) &lt; 0) {
		printf(&quot;open failed: %d\n&quot;, errno);
		exit(1);
	}
	/* set up the capture type and size */
        geo.rows = ROWS;
        geo.columns = COLS;
        geo.frames = 1;
        geo.oformat = METEOR_GEO_RGB24 ;

        if (ioctl(i, METEORSETGEO, &amp;geo) &lt; 0) {
		printf(&quot;ioctl failed: %d\n&quot;, errno);
		exit(1);
	}

	c = METEOR_FMT_NTSC;

        if (ioctl(i, METEORSFMT, &amp;c) &lt; 0) {
		printf(&quot;ioctl failed: %d\n&quot;, errno);
		exit(1);
	}

	c = METEOR_INPUT_DEV0;

        if (ioctl(i, METEORSINPUT, &amp;c) &lt; 0) {
		printf(&quot;ioctl failed: %d\n&quot;, errno);
		exit(1);
	}

	if ((c=read(i, &amp;buf[0], SIZE)) &lt; SIZE) {
		printf(&quot;read failed %d %d %d\n&quot;, c, i, errno);
		close(i);
		exit(1);
	}
	close(i);

	if ((o = open(&quot;rgb24.ppm&quot;, O_WRONLY | O_CREAT, 0644)) &lt; 0) {
		printf(&quot;ppm open failed: %d\n&quot;, errno);
		exit(1);
	}

	/* make PPM header and save to file */
	strcpy(&amp;header[0], &quot;P6 400 300 255 &quot;);
	header[2] = header[6]  = header[10] = header[14] = '\n';
	write (o, &amp;header[0], 15);
	/* save the RGB data to PPM file */
	for (p = &amp;buf[0]; p &lt; &amp;buf[SIZE]; ) {
		b[2] = *p++;		/* blue */
		b[1] = *p++;		/* green */
		b[0] = *p++;		/* red */
		*p++;			/* NULL byte */
		write(o,&amp;b[0], 3);	/* not very efficient */
	}
	close(o);
	exit(0);
}</pre> </li> <li>Memory mapped single capture or unsynchronized continuous capture. <p>The single capture mode is designed for conferencing tools such as <code>nv</code>. These tools need to control the starting of the image capture and also need several frames a second. The continuous capture mode is designed for applications that want free-running data.</p> <p>In this mode, the user opens the device, sets the capture mode and size (see: <code>METEORSETGEO</code> <a href="/docs/linux/man/2-ioctl/">ioctl</a>(2) call), <a href="/docs/linux/man/2-mmap/">mmap</a>(2)s the frame buffer memory into the user process space, and issues either the single-capture or the continuous capture call (see: <code>METEORCAPTUR</code> <a href="/docs/linux/man/2-ioctl/">ioctl</a>(2) call) to load the data into the memory mapped buffer.</p> <p>As explained in the <code>METEORCAPTUR</code> <a href="/docs/linux/man/2-ioctl/">ioctl</a>(2) call, the single frame capture <a href="/docs/linux/man/2-ioctl/">ioctl</a>(2) will block until the capture is complete, the continuous capture will return immediately.</p> <p>meteor_mmap_single_continuous.c</p> <pre>#include &lt;sys/types.h&gt;
#include &lt;sys/mman.h&gt;
#include &lt;sys/fcntl.h&gt;
#include &lt;machine/ioctl_meteor.h&gt;

extern int errno;
#define ROWS 480
#define COLS 640
#define SIZE (ROWS * COLS * 2)
main()
{
	struct meteor_geomet geo;
	char buf[SIZE];
	char *mmbuf;
	int i,c;

	if ((i = open(&quot;/dev/meteor0&quot;, O_RDONLY)) &lt; 0) {
		printf(&quot;open failed\n&quot;);
		exit(1);
	}

        geo.rows = ROWS;
        geo.columns = COLS;
        geo.frames = 1;
        geo.oformat = METEOR_GEO_RGB16 ;

        if (ioctl(i, METEORSETGEO, &amp;geo) &lt; 0) {
		printf(&quot;ioctl failed: %d\n&quot;, errno);
		exit(1);
	}

	c = METEOR_FMT_NTSC;

        if (ioctl(i, METEORSFMT, &amp;c) &lt; 0) {
		printf(&quot;ioctl failed: %d\n&quot;, errno);
		exit(1);
	}

	c = METEOR_INPUT_DEV0;

        if (ioctl(i, METEORSINPUT, &amp;c) &lt; 0) {
		printf(&quot;ioctl failed: %d\n&quot;, errno);
		exit(1);
	}

        mmbuf=(char *)mmap((caddr_t)0, SIZE, PROT_READ,
		MAP_SHARED, i, (off_t)0);

#ifdef SINGLE_MODE
	/* single frame capture */
	c = METEOR_CAP_SINGLE ;
        ioctl(i, METEORCAPTUR, &amp;c);	/* wait for the frame */

	/* directly access the frame buffer array data in mmbuf */
#else
	/* continuous frame capture */
	c = METEOR_CAP_CONTINOUS ;
        ioctl(i, METEORCAPTUR, &amp;c);	/* returns immediately */

	/* directly access the frame buffer array data in mmbuf */

	c = METEOR_CAP_STOP_CONT ;
        ioctl(i, METEORCAPTUR, &amp;c);	/* close will also stop capture */
#endif

	close(i);
	exit(0);
}</pre> </li> <li>Memory mapped, multi-frame ring buffer synchronize capture. <p>This continuous capture mode is synchronized with the application that processes up to 32 frames. This gives the advantages of both single and continuous capture modes.</p> <p>The kernel notifies the application of a new data by raising an application defined signal. The driver also shares a structure with the application that allows them to communicate which frame has been written by the kernel and which frame has been read by the application.</p> <p>The shared structure starts on the first page after your data. The structure address can be found by calculation:</p>  <p><code>(number_rows * number_columns * pixel_depth + 4095) &amp; 0xfffff000</code></p> or <p><code>((number_rows * number_columns * pixel_depth + 4095)/4096) * 4096</code></p> <p>The shared structure is of type <var>struct meteor_mem</var>. The two most important fields are called <var>active</var> and <var>num_active_buf</var>. <var>active</var> is a bitmap of frames written by the kernel. <var>num_active_bufs</var> is a count of frames marked in the <var>active</var> field. When a frame is read in by the driver, the <var>num_active_bufs</var> count is tested, if this count is below the threshold of number of active frames (value in <var>meteor_mem</var>'s <var>hiwat</var> variable), the bit representing frame number in the buffer is stored in the <var>active</var> variable, the <var>num_active_bufs</var> is incremented, the kernel then raises the specified signal to activate the user application. The user application's responsibility when getting the signal is to check the active bitmap to determine the lowest active frame, use the data as the application desires, clear the bitmap entry for that frame, and decrement the <var>num_active_bufs</var>. If the threshold of number of active frames (<var>hiwat</var>) has been exceeded, no new frames or signal from the kernel will occur until the <var>num_active_bufs</var> is less than or equal to <var>lowat</var>.</p> <p>The driver loads the frames in a round-robin fashion. It is expected that the user removes them in the same order. The driver does not check to see if the frame is already active.</p> <p>The <var>frame_size</var> and number of frames in the buffer are also provided to the <var>meteor_mem</var> structure, but changing these fields in the application will not change the operation of the driver.</p> <p>In programming for this mode, the user opens the device, sets the geometry, <a href="/docs/linux/man/2-mmap/">mmap</a>(2)s the data/common control structure, then starts the continuous capture mode. A special signal catcher is required to process the frames as they are read by the kernel.</p> <p>When specifying the geometry (see: <code>METEORSETGEO</code> <a href="/docs/linux/man/2-ioctl/">ioctl</a>(2) call), it is important that the number of frames is set greater than 1.</p> <p>skeleton_capture_n.c</p> <pre>#include &lt;sys/types.h&gt;
#include &lt;sys/mman.h&gt;
#include &lt;sys/fcntl.h&gt;
#include &lt;sys/signal.h&gt;
#include &lt;machine/ioctl_meteor.h&gt;

int video;  /* made global if you wish to stop capture in signal handler */
caddr_t data_frames;
struct meteor_mem *common_mem;
extern int errno;

#define FRAME_MAX

void
usr2_catcher()
{
#ifdef SIGNAL_STOP
	struct meteor_capframe capframe;	/* for ioctl */
#endif
	char *frame;

	/* find frame */
	frame = (char *) (data_frames + sig_cnt * common_mem-&gt;frame_size) ;

	/* add frame processing here */
	/* deactivate frame */
	common_mem-&gt;active &amp;= ~(1 &lt;&lt; (sig_cnt % 16));
	common_mem-&gt;num_active_bufs--;

	/* process next frame on next interrupt */
	sig_cnt = ((sig_cnt+1) % FRAME_MAX);

#ifdef SIGNAL_STOP
	if (some_condition_requiring_stopping) {
		capframe.command=METEOR_CAP_STOP_FRAMES;

		if (ioctl(i, METEORCAPFRM, &amp;capframe) &lt; 0) {
			printf(&quot;METEORCAPFRM failed %d\n&quot;, errno);
			exit(1);
		}
	}
#endif
}

main()
{
	struct meteor_geomet geo;
	int height, width, depth, frames, size;
	struct meteor_capframe capframe;

	if ((i = open(&quot;/dev/meteor0&quot;, O_RDONLY)) &lt; 0) {
		printf(&quot;open failed\n&quot;);
		exit(1);
	}
	printf(&quot;test %d %d\n&quot;, errno, i);

        height = geo.rows = 120;
        width= geo.columns = 320;
        frames = geo.frames = FRAME_MAX;
	depth = 2;	/* 2 bytes per pixel for RGB*/

        geo.oformat = METEOR_GEO_RGB16;

        if (ioctl(i, METEORSETGEO, &amp;geo) &lt; 0) {
		printf(&quot;METEORSETGEO failed %d\n&quot;, errno);
		exit(1);
	}

	c = METEOR_FMT_NTSC;

        if (ioctl(i, METEORSFMT, &amp;c) &lt; 0) {
		printf(&quot;ioctl failed: %d\n&quot;, errno);
		exit(1);
	}

	c = METEOR_INPUT_DEV0;

        if (ioctl(i, METEORSINPUT, &amp;c) &lt; 0) {
		printf(&quot;ioctl failed: %d\n&quot;, errno);
		exit(1);
	}

	size = ((width*height*depth*frames+4095)/4096)*4096;
	/* add one page after data for meteor_mem */
	data_frames = mmap((caddr_t)0, size + 4096, PROT_READ | PROT_WRITE,
						MAP_SHARED, i, (off_t)0);

	if (data_frames == (caddr_t) MAP_FAILED) return (0);

	/* common_mem is located at page following data */
	common_mem = (struct meteor_mem *) (y + size);

	signal(SIGUSR2, usr2_catcher);	/* catch new frame message */

	capframe.command=METEOR_CAP_N_FRAMES;
	capframe.signal=SIGUSR2;
	capframe.lowat=12;		/* must be &lt; hiwat */
	capframe.hiwat=14;		/* must be &lt; FRAME_MAX */

					/* start the sync capture */
        if (ioctl(i, METEORCAPFRM, &amp;capframe) &lt; 0) {
		printf(&quot;METEORCAPFRM failed %d\n&quot;, errno);
		exit(1);
	}

	/* this is the background working area, or you can sleep */

	/* to stop capture */
	capframe.command=METEOR_CAP_STOP_FRAMES;

        if (ioctl(i, METEORCAPFRM, &amp;capframe) &lt; 0) {
		printf(&quot;METEORCAPFRM failed %d\n&quot;, errno);
		exit(1);
	}
}</pre> </li>
</ol> <h3>Meteor IOCTL Call and Parameters</h3>
<p>The <code>meteor</code> capture driver has <a href="/docs/linux/man/2-ioctl/">ioctl</a>(2) requests for capturing, reading card status, for setting and reading the geometry, and for setting and reading the attributes.</p>

<p>IT IS VERY IMPORTANT TO CHECK FOR ERRORS ON THESE RETURNING IOCTLs.</p><p>Errors indicate that something is very wrong with the <a href="/docs/linux/man/2-ioctl/">ioctl</a>(2) and the application should not attempt to proceed further with capturing. The <code>meteor</code> capture driver still makes attempts to stop the next capture step if an error occurred in a previous step but was ignored by the application programmer.</p><ol> <li><a href="/docs/linux/man/2-ioctl/">ioctl</a>(2) requests <code>METEORSETGEO</code> and <code>METEORGETGEO</code> <p><code>METEORSETGEO</code> and <code>METEORGETGEO</code> are used to set and read the input size, input device, and output format for frame capture.</p> <p>These <a href="/docs/linux/man/2-ioctl/">ioctl</a>(2) routines use the <var>meteor_geomet</var> structure that has the following entries:</p> <dl> 
<dt><var>rows</var></dt> 
<dd>number of rows (lines high) in output image</dd> 
<dt><var>columns</var></dt> 
<dd>number of pixels in a row (width) in output image</dd> 
<dt><var>frames</var></dt> 
<dd>number of frames in buffer. Should be 1, unless using the multi-framed synchronous capture mode (<code>METEORCAPFRM</code>) which REQUIRES frames to be larger than 1. <p>Note: if <var>rows</var>, <var>columns</var> or <var>frames</var> is not changed, then the existing values are used. The system defaults is 640x480x1.</p> </dd> 
<dt><var>oformat</var></dt> 
<dd>you may choose one of the following output format: <dl> 
<dt><code>METEOR_GEO_RGB16</code></dt> 
<dd>(RGB 16 bits xrrrrrgg gggbbbbb default)</dd> 
<dt><code>METEOR_GEO_RGB24</code></dt> 
<dd>(RGB 24 bits packed in 32 bits: 00000000 rrrrrrrr gggggggg bbbbbbbb)</dd> 
<dt><code>METEOR_GEO_YUV_PACKED</code></dt> 
<dd>(4-2-2 YUV 16 bits packed byte format: u0 y0 v0 y1 u1 y2 v1 y3 ...)</dd> 
<dt><code>METEOR_GEO_YUV_PLANER</code></dt> 
<dd>(4-2-2 YUV 16 bits planer format: rows * columns bytes of y rows * column / 4 bytes of even u rows * column / 4 bytes of even v rows * column / 4 bytes of odd u rows * column / 4 bytes of odd v)</dd> </dl> </dd> </dl> <p>The <code>METEORSETGEO</code> <a href="/docs/linux/man/2-ioctl/">ioctl</a>(2) will fail if more than one entry from a category is selected. It is highly recommended that a <code>METEORSETGEO</code> is done before capturing data because you cannot guarantee the initial mode the card.</p> <p>The <code>METEORSETGEO</code> will also attempt to reallocate a new contiguous kernel buffer if the new geometry exceeds the old geometry. On the other hand, if the new geometry will fit in the existing buffer, the existing buffer is used.</p> <p>If <code>METEORSETGEO</code> fails the <a href="/docs/linux/man/2-ioctl/">ioctl</a>(2) will return a value of -1 and the external variable <var>errno</var> will be set to:</p> <dl> 
<dt>[<code>EINVAL</code>]</dt> 
<dd>invalid <var>meteor_geomet</var> structure pointer, <var>rows</var>, <var>columns</var>, <var>frames</var> were invalid.</dd> 
<dt>[<code>ENOMEM</code>]</dt> 
<dd>could not allocate the contiguous block.</dd> </dl> </li> <li><a href="/docs/linux/man/2-ioctl/">ioctl</a>(2) requests <code>METEORSFMT</code> and <code>METEORGFMT</code> <p><code>METEORSFMT</code> and <code>METEORGFMT</code> are used to set and read the camera input standard format.</p> <p>Possible formats are:</p>  <dl> 
<dt><code>METEOR_FMT_NTSC</code></dt> 
<dd>NTSC (default mode)</dd> 
<dt><code>METEOR_FMT_PAL</code></dt> 
<dd>PAL</dd> 
<dt><code>METEOR_FMT_SECAM</code></dt> 
<dd>SECAM</dd> 
<dt><code>METEOR_FMT_AUTOMODE</code></dt> 
<dd>Autodetect.</dd> </dl> </li> <li><a href="/docs/linux/man/2-ioctl/">ioctl</a>(2) requests <code>METEORSINPUT</code> and <code>METEORGINPUT</code> <p><code>METEORSINPUT</code> and <code>METEORGINPUT</code> are used to set and read the camera input device. Using the DB9 connector on the Meteor card, 4 input devices can be connected and an input camera can be selected with this <a href="/docs/linux/man/2-ioctl/">ioctl</a>(2).</p> <p>Possible formats are:</p>  <dl> 
<dt><code>METEOR_INPUT_DEV0</code></dt> 
<dd>(default if none specified)</dd> 
<dt><code>METEOR_INPUT_DEV_RCA</code></dt> 
<dd>(same as METEOR_INPUT_DEV0)</dd> 
<dt><code>METEOR_INPUT_DEV1</code></dt> <dd style="width: auto;"> </dd> 
<dt><code>METEOR_INPUT_DEV2</code></dt> <dd style="width: auto;"> </dd> 
<dt><code>METEOR_INPUT_DEV_SVIDEO</code></dt> 
<dd>(same as METEOR_INPUT_DEV2)</dd> </dl> </li> <li><a href="/docs/linux/man/2-ioctl/">ioctl</a>(2) request <code>METEORSTATUS</code> <p><code>METEORSTATUS</code> is used to read the status of the Meteor capture card and returns the following information:</p> <table> <tr> <td><code>METEOR_STATUS_ID_MASK </code></td> <td>4 bit ID of the SAA7196 scaler chip.  </td> </tr> <tr> <td><code>METEOR_STATUS_DIR </code></td> <td>0 =</td> <td>scaler uses internal source.</td> </tr> <tr> <td></td> <td>1 =</td> <td>scaler uses external data of expansion bus.  </td> </tr> <tr> <td><code>METEOR_STATUS_OEF </code></td> <td>0 =</td> <td>even field detected.</td> </tr> <tr> <td></td> <td>1 =</td> <td>odd field detected.  </td> </tr> <tr> <td><code>METEOR_STATUS_SVP </code></td> <td>VRAM Port state:</td> </tr> <tr> <td></td> <td>0 =</td> <td>inputs HFL and INCADDR inactive.</td> </tr> <tr> <td></td> <td>1 =</td> <td>inputs HFL and INCADDR active.  </td> </tr> <tr> <td><code>METEOR_STATUS_STTC </code></td> <td>0 =</td> <td>TV horizontal time constant (slow).</td> </tr> <tr> <td></td> <td>1 =</td> <td>VCR horizontal time constant (fast).  </td> </tr> <tr> <td><code>METEOR_STATUS_HCLK </code></td> <td>0 =</td> <td>Horizontal Phase Lock Loop locked.</td> </tr> <tr> <td></td> <td>1 =</td> <td>Horizontal Phase Lock Loop unlocked.  </td> </tr> <tr> <td><code>METEOR_STATUS_FIDT </code></td> <td>0 =</td> <td>50 Hz Field detected.</td> </tr> <tr> <td></td> <td>1 =</td> <td>60 Hz Field detected.  </td> </tr> <tr> <td><code>METEOR_STATUS_ALTD </code></td> <td>0 =</td> <td>no line alternating color burst detected.</td> </tr> <tr> <td></td> <td>1 =</td> <td>line alternating color burst detected (PAL/SECAM).  </td> </tr> <tr> <td><code>METEOR_STATUS_CODE </code></td> <td>0 =</td> <td>no color information detected.</td> </tr> <tr> <td></td> <td>1 =</td> <td>color information detected.</td> </tr> </table> </li> <li><a href="/docs/linux/man/2-ioctl/">ioctl</a>(2) request <code>METEORCAPTUR</code> <p><code>METEORCAPTUR</code> is used to single frame capture or unsynchronized continuous capture.</p> <p>The single frame capture <a href="/docs/linux/man/2-ioctl/">ioctl</a>(2) request will return only after a frame has been captured and transferred to the frame buffer.</p> <p>The unsynchronized continuous capture will return immediately and data is directly deposited into the buffer when it is available. Since this is unsynchronized, it is possible the data is being written by the kernel while being read by the application.</p> <p>These <a href="/docs/linux/man/2-ioctl/">ioctl</a>(2) routines use the following settings:</p>  <dl> 
<dt><code>METEOR_CAP_SINGLE</code></dt> 
<dd>capture one frame</dd> 
<dt><code>METEOR_CAP_CONTINOUS</code></dt> 
<dd>unsynchronized continuous capture</dd> 
<dt><code>METEOR_CAP_STOP_CONT</code></dt> 
<dd>stop the unsynchronized continuous capture</dd> </dl> <p>If <code>METEORCAPTUR</code> fails the <a href="/docs/linux/man/2-ioctl/">ioctl</a>(2) will return a value of -1 and the external variable <var>errno</var> will be set to:</p> <dl> 
<dt>[<code>EINVAL</code>]</dt> 
<dd>invalid capture command value</dd> 
<dt>[<code>ENXIO</code>]</dt> 
<dd>there is not internal buffer to hold the frame. This indicates the previous set geometry <a href="/docs/linux/man/2-ioctl/">ioctl</a>(2) failed.</dd> 
<dt>[<code>EIO</code>]</dt> 
<dd>card is already capturing.</dd> </dl> </li> <li><a href="/docs/linux/man/2-ioctl/">ioctl</a>(2) request <code>METEORCAPFRM</code> <p><code>METEORCAPFRM</code> is used for synchronous capture of multiple frames.</p> <p>This <a href="/docs/linux/man/2-ioctl/">ioctl</a>(2) routine uses the <var>meteor_capture</var> structure that has the following entries:</p> <dl> 
<dt><var>command</var></dt> 
<dd>possible values for <var>command</var> are: <dl> 
<dt><code>METEOR_CAP_STOP_FRAMES</code></dt> 
<dd>stop the capture; does not use the other variable in structure.</dd> 
<dt><code>METEOR_CAP_N_FRAMES</code></dt> 
<dd>start the capture using the other variables in the structure as inputs</dd> </dl> </dd> 
<dt><var>signal</var></dt> 
<dd>signal to send to application when a new frame has been captured. This signal will only be raised if the captured frame is saved.</dd> 
<dt><var>lowat</var></dt> 
<dd>see below</dd> 
<dt><var>hiwat</var></dt> 
<dd>see below</dd> </dl> <p>When a new frame is completed, the driver checks the current unread frame count stored in shared variable (the shared variable is stored in the <var>meteor_mem</var> structure) <var>num_active_buf</var>; if the count is larger than <var>hiwat</var>, the driver will not store any new frames and will not send capture signal to the user application until the <var>num_active_buf</var> is lower than <var>lowat</var>.</p> <p>If <code>METEORCAPFRM</code> fails the <a href="/docs/linux/man/2-ioctl/">ioctl</a>(2) will return a value of -1 and the external variable <var>errno</var> will be set to:</p> <dl> 
<dt>[<code>EINVAL</code>]</dt> 
<dd>invalid meteor_geomet structure pointer or bad command.</dd> 
<dt>[<code>ENXIO</code>]</dt> 
<dd>there is not internal buffer to hold the frame. This indicates the previous set geometry <a href="/docs/linux/man/2-ioctl/">ioctl</a>(2) failed.</dd> 
<dt>[<code>EIO</code>]</dt> 
<dd>card is already capturing.</dd> </dl> </li> <li><a href="/docs/linux/man/2-ioctl/">ioctl</a>(2) requests <code>METEORSCHCV</code> and <code>METEORGCHCV</code> <p><code>METEORSCHCV</code> and <code>METEORGCHCV</code> are used to set and get the chrominance gain control and effects the UV output amplitude.</p> <p>If <code>METEORSCHCV</code> or <code>METEORGCHCV</code> fails the <a href="/docs/linux/man/2-ioctl/">ioctl</a>(2) will return a value of -1 and the external variable <var>errno</var> will be set to:</p> <dl> 
<dt>[<code>EINVAL</code>]</dt> 
<dd>invalid unsigned char pointer.</dd> </dl> </li> <li><a href="/docs/linux/man/2-ioctl/">ioctl</a>(2) requests <code>METEORGHUE</code> and <code>METEORSHUE</code> <p><code>METEORGHUE</code> and <code>METEORSHUE</code> are used to get and set the hue. The signed character has legal values are from +127 which represent +178.6 degrees to -128 which represents -180 degrees.</p> <p>If <code>METEORGHUE</code> or <code>METEORSHUE</code> fails the <a href="/docs/linux/man/2-ioctl/">ioctl</a>(2) will return a value of -1 and the external variable <var>errno</var> will be set to:</p> <dl> 
<dt>[<code>EINVAL</code>]</dt> 
<dd>invalid signed char pointer.</dd> </dl> </li> <li><a href="/docs/linux/man/2-ioctl/">ioctl</a>(2) requests <code>METEORSCOUNT</code> and <code>METEORGCOUNT</code> <p><code>METEORGCOUNT</code> is used to get the count of frame errors, DMA errors and count of the number of frames captured that have occurred since the device was opened. <code>METEORSCOUNT</code> can be used to reinitialize the counters.</p> <p>This <a href="/docs/linux/man/2-ioctl/">ioctl</a>(2) routines use the <var>meteor_counts</var> structure that has the following entries:</p> <dl> 
<dt><var>fifo_errors</var></dt> 
<dd>number of FIFO errors since device was opened.</dd> 
<dt><var>dma_errors</var></dt> 
<dd>number of DMA errors since device was opened.</dd> 
<dt><var>frame_count</var></dt> 
<dd>number of frames captured since device was opened.</dd> </dl> <p>If <code>METEORSCOUNT</code> or <code>METEORGCOUNT</code> fails the <a href="/docs/linux/man/2-ioctl/">ioctl</a>(2) will return a value of -1 and the external variable <var>errno</var> will be set to:</p> <dl> 
<dt>[<code>EINVAL</code>]</dt> 
<dd>invalid meteor_counts structure pointer.</dd> </dl> </li>
</ol> <h2>AUTHORS</h2>
<p>Jim Lowe &lt;<a href="mailto:james@miller.cs.uwm.edu">james@miller.cs.uwm.edu</a>&gt; <br/> Mark Tinguely &lt;<a href="mailto:tinguely@plains.nodak.edu">tinguely@plains.nodak.edu</a>&gt;</p> <h2>BUGS</h2>
<p>The <code>meteor</code> driver no longer works at all.</p>
