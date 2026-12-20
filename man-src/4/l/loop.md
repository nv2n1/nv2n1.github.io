---
title: "loop(4)"
name: "loop"
section: "4"
letter: "l"
url: "/docs/linux/man/4-loop/"
description: "loop, loop-control – loop devices"
---

<p>loop, loop-control – loop devices</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;linux/loop.h&gt;</code></pre><h2>DESCRIPTION</h2>
<p>The loop device is a block device that maps its data blocks not to a physical device such as a hard disk or optical disk drive, but to the blocks of a regular file in a filesystem or to another block device. This can be useful for example to provide a block device for a filesystem image stored in a file, so that it can be mounted with the <b><a href="/docs/linux/man/8-mount/">mount</a></b>(8) command. You could do</p>

<pre>$<b> dd if=/dev/zero of=file.img bs=1MiB count=10</b>;
$<b> sudo losetup /dev/loop4 file.img</b>;
$<b> sudo mkfs -t ext4 /dev/loop4</b>;
$<b> sudo mkdir /myloopdev</b>;
$<b> sudo mount /dev/loop4 /myloopdev</b>;
</pre><p>See <b><a href="/docs/linux/man/8-losetup/">losetup</a></b>(8) for another example.</p>
<p>A transfer function can be specified for each loop device for encryption and decryption purposes.</p>
<p>The following <b><a href="/docs/linux/man/2-ioctl/">ioctl</a></b>(2) operations are provided by the loop block device:</p>
<dl> 
<dt><b>LOOP_SET_FD</b></dt> 
<dd>Associate the loop device with the open file whose file descriptor is passed as the (third) <b><a href="/docs/linux/man/2-ioctl/">ioctl</a></b>(2) argument.</dd> 
<dt><b>LOOP_CLR_FD</b></dt> 
<dd>Disassociate the loop device from any file descriptor.</dd> 
<dt><b>LOOP_SET_STATUS</b></dt> 
<dd>Set the status of the loop device using the (third) <b><a href="/docs/linux/man/2-ioctl/">ioctl</a></b>(2) argument. This argument is a pointer to a <i>loop_info</i> structure, defined in <i>&lt;linux/loop.h&gt;</i> as:</dd>
</dl>
<dl> 
 
<dd> <br/> <pre>struct loop_info {
    int           lo_number;      /* ioctl r/o */
    dev_t         lo_device;      /* ioctl r/o */
    unsigned long lo_inode;       /* ioctl r/o */
    dev_t         lo_rdevice;     /* ioctl r/o */
    int           lo_offset;
    int           lo_encrypt_type;
    int           lo_encrypt_key_size;  /* ioctl w/o */
    int           lo_flags;       /* ioctl r/w (r/o before
                                     Linux 2.6.25) */
    char          lo_name[LO_NAME_SIZE];
    unsigned char lo_encrypt_key[LO_KEY_SIZE];
                                  /* ioctl w/o */
    unsigned long lo_init[2];
    char          reserved[4];
};
    </pre> </dd> 
 
<dd>The encryption type (<i>lo_encrypt_type</i>) should be one of <b>LO_CRYPT_NONE</b>, <b>LO_CRYPT_XOR</b>, <b>LO_CRYPT_DES</b>, <b>LO_CRYPT_FISH2</b>, <b>LO_CRYPT_BLOW</b>, <b>LO_CRYPT_CAST128</b>, <b>LO_CRYPT_IDEA</b>, <b>LO_CRYPT_DUMMY</b>, <b>LO_CRYPT_SKIPJACK</b>, or (since Linux 2.6.0) <b>LO_CRYPT_CRYPTOAPI</b>.</dd> 
 
<dd>The <i>lo_flags</i> field is a bit mask that can include zero or more of the following:</dd>
</dl> <dl> 
<dt><b>LO_FLAGS_READ_ONLY</b></dt> 
<dd>The loopback device is read-only.</dd> 
<dt><b>LO_FLAGS_AUTOCLEAR</b> (since Linux 2.6.25)</dt> 
<dd>The loopback device will autodestruct on last close.</dd> 
<dt><b>LO_FLAGS_PARTSCAN</b> (since Linux 3.2)</dt> 
<dd>Allow automatic partition scanning.</dd> 
<dt><b>LO_FLAGS_DIRECT_IO</b> (since Linux 4.10)</dt> 
<dd>Use direct I/O mode to access the backing file.</dd>
</dl> <dl> 
 
<dd>The only <i>lo_flags</i> that can be modified by <b>LOOP_SET_STATUS</b> are <b>LO_FLAGS_AUTOCLEAR</b> and <b>LO_FLAGS_PARTSCAN</b>.</dd>
</dl>
<dl> 
<dt><b>LOOP_GET_STATUS</b></dt> 
<dd>Get the status of the loop device. The (third) <b><a href="/docs/linux/man/2-ioctl/">ioctl</a></b>(2) argument must be a pointer to a <i>struct loop_info</i>.</dd> 
<dt><b>LOOP_CHANGE_FD</b> (since Linux 2.6.5)</dt> 
<dd>Switch the backing store of the loop device to the new file identified file descriptor specified in the (third) <b><a href="/docs/linux/man/2-ioctl/">ioctl</a></b>(2) argument, which is an integer. This operation is possible only if the loop device is read-only and the new backing store is the same size and type as the old backing store.</dd> 
<dt><b>LOOP_SET_CAPACITY</b> (since Linux 2.6.30)</dt> 
<dd>Resize a live loop device. One can change the size of the underlying backing store and then use this operation so that the loop driver learns about the new size. This operation takes no argument.</dd> 
<dt><b>LOOP_SET_DIRECT_IO</b> (since Linux 4.10)</dt> 
<dd>Set DIRECT I/O mode on the loop device, so that it can be used to open backing file. The (third) <b><a href="/docs/linux/man/2-ioctl/">ioctl</a></b>(2) argument is an unsigned long value. A nonzero represents direct I/O mode.</dd> 
<dt><b>LOOP_SET_BLOCK_SIZE</b> (since Linux 4.14)</dt> 
<dd>Set the block size of the loop device. The (third) <b><a href="/docs/linux/man/2-ioctl/">ioctl</a></b>(2) argument is an unsigned long value. This value must be a power of two in the range [512,pagesize]; otherwise, an <b>EINVAL</b> error results.</dd> 
<dt><b>LOOP_CONFIGURE</b> (since Linux 5.8)</dt> 
<dd>Setup and configure all loop device parameters in a single step using the (third) <b><a href="/docs/linux/man/2-ioctl/">ioctl</a></b>(2) argument. This argument is a pointer to a <i>loop_config</i> structure, defined in <i>&lt;linux/loop.h&gt;</i> as:</dd>
</dl>
<dl> 
 
<dd> <br/> <pre>struct loop_config {
    __u32               fd;
    __u32               block_size;
    struct loop_info64  info;
    __u64               __reserved[8];
};
    </pre> </dd> 
 
<dd>In addition to doing what <b>LOOP_SET_STATUS</b> can do, <b>LOOP_CONFIGURE</b> can also be used to do the following:</dd>
</dl> <dl> 
<dt>•</dt> 
<dd>set the correct block size immediately by setting <i>loop_config.block_size</i>;</dd> 
<dt>•</dt> 
<dd>explicitly request direct I/O mode by setting <b>LO_FLAGS_DIRECT_IO</b> in <i>loop_config.info.lo_flags</i>; and</dd> 
<dt>•</dt> 
<dd>explicitly request read-only mode by setting <b>LO_FLAGS_READ_ONLY</b> in <i>loop_config.info.lo_flags</i>.</dd>
</dl> <p>Since Linux 2.6, there are two new <b><a href="/docs/linux/man/2-ioctl/">ioctl</a></b>(2) operations:</p>
<dl> 
<dt><b>LOOP_SET_STATUS64</b></dt> 
<dd></dd> 
<dt><b>LOOP_GET_STATUS64</b></dt> 
<dd>These are similar to <b>LOOP_SET_STATUS</b> and <b>LOOP_GET_STATUS</b> described above but use the <i>loop_info64</i> structure, which has some additional fields and a larger range for some other fields:</dd>
</dl>
<dl> 
 
<dd> <br/> <pre>struct loop_info64 {
    uint64_t lo_device;           /* ioctl r/o */
    uint64_t lo_inode;            /* ioctl r/o */
    uint64_t lo_rdevice;          /* ioctl r/o */
    uint64_t lo_offset;
    uint64_t lo_sizelimit;  /* bytes, 0 == max available */
    uint32_t lo_number;           /* ioctl r/o */
    uint32_t lo_encrypt_type;
    uint32_t lo_encrypt_key_size; /* ioctl w/o */
    uint32_t lo_flags; i          /* ioctl r/w (r/o before
                                     Linux 2.6.25) */
    uint8_t  lo_file_name[LO_NAME_SIZE];
    uint8_t  lo_crypt_name[LO_NAME_SIZE];
    uint8_t  lo_encrypt_key[LO_KEY_SIZE]; /* ioctl w/o */
    uint64_t lo_init[2];
};
    </pre> </dd>
</dl> <h3>/dev/loop-control</h3>
<p>Since Linux 3.1, the kernel provides the <i>/dev/loop-control</i> device, which permits an application to dynamically find a free device, and to add and remove loop devices from the system. To perform these operations, one first opens <i>/dev/loop-control</i> and then employs one of the following <b><a href="/docs/linux/man/2-ioctl/">ioctl</a></b>(2) operations:</p>
<dl> 
<dt><b>LOOP_CTL_GET_FREE</b></dt> 
<dd>Allocate or find a free loop device for use. On success, the device number is returned as the result of the call. This operation takes no argument.</dd> 
<dt><b>LOOP_CTL_ADD</b></dt> 
<dd>Add the new loop device whose device number is specified as a long integer in the third <b><a href="/docs/linux/man/2-ioctl/">ioctl</a></b>(2) argument. On success, the device index is returned as the result of the call. If the device is already allocated, the call fails with the error <b>EEXIST</b>.</dd> 
<dt><b>LOOP_CTL_REMOVE</b></dt> 
<dd>Remove the loop device whose device number is specified as a long integer in the third <b><a href="/docs/linux/man/2-ioctl/">ioctl</a></b>(2) argument. On success, the device number is returned as the result of the call. If the device is in use, the call fails with the error <b>EBUSY</b>.</dd>
</dl> <h2>FILES</h2>
<dl> 
<dt><i>/dev/loop*</i></dt> 
<dd>The loop block special device files.</dd>
</dl> <h2>EXAMPLES</h2>
<p>The program below uses the <i>/dev/loop-control</i> device to find a free loop device, opens the loop device, opens a file to be used as the underlying storage for the device, and then associates the loop device with the backing store. The following shell session demonstrates the use of the program:</p>

<pre>$<b> dd if=/dev/zero of=file.img bs=1MiB count=10</b>;
10+0 records in
10+0 records out
10485760 bytes (10 MB) copied, 0.00609385 s, 1.7 GB/s
$<b> sudo ./mnt_loop file.img</b>;
loopname = /dev/loop5
</pre><h3>Program source</h3>

<pre>#include &lt;err.h&gt;
#include &lt;fcntl.h&gt;
#include &lt;linux/loop.h&gt;
#include &lt;sys/ioctl.h&gt;
#include &lt;stdio.h&gt;
#include &lt;stdlib.h&gt;
#include &lt;unistd.h&gt;
int
main(int argc, char *argv[])
{
    int loopctlfd, loopfd, backingfile;
    long devnr;
    char loopname[4096];
    if (argc != 2) {
        fprintf(stderr, &quot;Usage: %s backing-file\n&quot;, argv[0]);
        exit(EXIT_FAILURE);
    }
    loopctlfd = open(&quot;/dev/loop-control&quot;, O_RDWR);
    if (loopctlfd == -1)
        err(EXIT_FAILURE, &quot;open: /dev/loop-control&quot;);
    devnr = ioctl(loopctlfd, LOOP_CTL_GET_FREE);
    if (devnr == -1)
        err(EXIT_FAILURE, &quot;ioctl-LOOP_CTL_GET_FREE&quot;);
    sprintf(loopname, &quot;/dev/loop%ld&quot;, devnr);
    printf(&quot;loopname = %s\n&quot;, loopname);
    loopfd = open(loopname, O_RDWR);
    if (loopfd == -1)
        err(EXIT_FAILURE, &quot;open: loopname&quot;);
    backingfile = open(argv[1], O_RDWR);
    if (backingfile == -1)
        err(EXIT_FAILURE, &quot;open: backing-file&quot;);
    if (ioctl(loopfd, LOOP_SET_FD, backingfile) == -1)
        err(EXIT_FAILURE, &quot;ioctl-LOOP_SET_FD&quot;);
    exit(EXIT_SUCCESS);
}
</pre> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-losetup/">losetup</a></b>(8), <b><a href="/docs/linux/man/8-mount/">mount</a></b>(8)</p>
