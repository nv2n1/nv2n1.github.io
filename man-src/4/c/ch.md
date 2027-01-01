---
title: "ch(4)"
name: "ch"
section: "4"
letter: "c"
url: "/docs/linux/man/4-ch/"
description: "ch – SCSI media-changer (juke box) driver"
---

<p><code>ch</code> – SCSI media-changer (juke box) driver</p> <h2>SYNOPSIS</h2>
<pre><code>device ch</code></pre><h2>DESCRIPTION</h2>
<p>The <code>ch</code> driver provides support for a <i>SCSI</i> media changer. It allows many slots of media to be multiplexed between a number of drives. The changer device may optionally be equipped with a bar code reader, which reads label information attached to the media.</p>
<p>A SCSI adapter must also be separately configured into the system before a SCSI changer can be configured.</p>
<p>As the SCSI adapter is probed during boot, the <i>SCSI</i> bus is scanned for devices. Any devices found which answer as 'Changer' type devices will be 'attached' to the <code>ch</code> driver. In FreeBSD releases prior to 2.1, the first found will be attached as <i>ch0</i> and the next, <i>ch1</i> etc. Beginning in 2.1 it is possible to specify what ch unit a device should come on line as; refer to scsi(4) for details on kernel configuration.</p> <h2>KERNEL CONFIGURATION</h2>
<p>It is only necessary to explicitly configure one <code>ch</code> device; data structures are dynamically allocated as media changes are found on the SCSI bus.</p> <h2>IOCTLS</h2>
<p>User mode programs communicate with the changer driver through a number of ioctls which are described below. Changer element addresses used in the communication between the kernel and the changer device are mapped to zero-based logical addresses. Element types are specified as follows:</p>
<dl> 
<dt><code>CHET_MT</code></dt> 
<dd>Medium transport element (picker).</dd> 
<dt><code>CHET_ST</code></dt> 
<dd>Storage element (slot).</dd> 
<dt><code>CHET_IE</code></dt> 
<dd>Import/export element (portal).</dd> 
<dt><code>CHET_DT</code></dt> 
<dd>Data transfer element (drive).</dd>
</dl>
<p>The following <a href="/docs/linux/man/2-ioctl/">ioctl</a>(2) calls apply to the changer. They are defined in the header file <code>&lt;sys/chio.h&gt;</code>.</p>
<dl> 
<dt><code>CHIOMOVE</code></dt> 
<dd>(<var>struct changer_move</var>) Move a medium from one element to another (<b>MOVE MEDIUM</b>) using the current picker. The source and destination elements are specified in a changer_move structure, which includes at least the following fields: <pre>u_int cm_fromtype; /* element type to move from */
u_int cm_fromunit; /* logical unit of from element */
u_int cm_totype;   /* element type to move to */
u_int cm_tounit;   /* logical unit of to element */
u_int cm_flags;	   /* misc. flags */</pre> If the <code>CM_INVERT</code> in the <var>cm_flags</var> field is set, the medium changer is instructed to flip the medium while moving it.</dd> 
<dt><code>CHIOEXCHANGE</code></dt> 
<dd>(<var>struct changer_exchange</var>) Move the medium located in the source element to the first destination element, and move the medium that had been in the first destination element to the second destination element. In case of a simple exchange, the source and second destination elements should be the same. The current picker is used to perform the operation. The addresses of the affected elements is specified to the ioctl in a <var>changer_exchange</var> structure which includes at least the following fields: <pre>u_int ce_srctype;	 /* element type of source */
u_int ce_srcunit;	 /* logical unit of source */
u_int ce_fdsttype; /* element type of first destination */
u_int ce_fdstunit; /* logical unit of first destination */
u_int ce_sdsttype; /* element type of second destination */
u_int ce_sdstunit; /* logical unit of second destination */
u_int ce_flags;	 /* misc. flags */</pre> In <var>ce_flags</var>, <code>CM_INVERT1</code> and/or <code>CM_INVERT2</code> may be set to flip the first or second medium during the exchange operation, respectively. <p><i>This operation is untested</i>.</p> </dd> 
<dt><code>CHIOPOSITION</code></dt> 
<dd>(<var>struct changer_position</var>) Position the current picker in front of the specified element. The element is specified with a changer_position structure, which includes at least the following elements: <pre>u_int cp_type;  /* element type */
u_int cp_unit;  /* logical unit of element */
u_int cp_flags; /* misc. flags */</pre> The <var>cp_flags</var> field may be set to <code>CP_INVERT</code> to invert the picker during the operation.</dd> 
<dt><code>CHIOGPICKER</code></dt> 
<dd>(<var>int</var>) Return the logical address of the current picker.</dd> 
<dt><code>CHIOSPICKER</code></dt> 
<dd>(<var>int</var>) Select the picker specified by the given logical address.</dd> 
<dt><code>CHIOGPARAMS</code></dt> 
<dd>(<var>struct changer_params</var>) Return the configuration parameters for the media changer. This ioctl fills the changer_params structure passed by the user with at least the following fields: <pre>u_int cp_npickers; /* number of pickers */
u_int cp_nslots;   /* number of slots */
u_int cp_nportals; /* number of import/export portals */
u_int cp_ndrives;  /* number of drives */</pre> <p>This call can be used by applications to query the dimensions of the jukebox before using the <code>CHIGSTATUS</code> ioctl to query the jukebox status.</p> </dd> 
<dt><code>CHIOIELEM</code></dt> 
<dd>Perform the <b>INITIALIZE ELEMENT STATUS</b> call on the media changer device. This forces the media changer to update its internal status information with respect to loaded media. It also scans any barcode labels provided that it has a label reader. The <code>ch</code> driver's status is not affected by this call.</dd> 
<dt><code>CHIOGSTATUS</code></dt> 
<dd>(<var>struct changer_element_status_request</var>) Perform the <b>READ ELEMENT STATUS</b> call on the media changer device. This call reads the element status information of the media changer and converts it to an array of <var>changer_element_status</var> structures. <p>With each call to <code>CHIOGSTATUS</code>, the status of one or more elements of one type may be queried.</p> <p>The application passes a <var>changer_element_status_request</var> structure to the <code>ch</code> driver which contains the following fields:</p> <pre>u_int                          cesr_element_type;
u_int                          cesr_element_base;
u_int                          cesr_element_count;
u_int                          cesr_flags;
struct changer_element_status *cesr_element_status;</pre> <p>This structure is read by the driver to determine the type, logical base address and number of elements for which information is to be returned in the array of <var>changer_element_status</var> structures pointed to by the <var>cesr_element_status</var> field. The application must allocate enough memory for <var>cesr_element_count</var> status structures (see below). The <var>cesr_flags</var> can optionally be set to <code>CESR_VOLTAGS</code> to indicate that volume tag (bar code) information is to be read from the jukebox and returned.</p> <p>The <var>cesr_element_base</var> and <var>cesr_element_count</var> fields must be valid with respect to the physical configuration of the changer. If they are not, the <code>CHIOGSTATUS</code> ioctl returns the <code>EINVAL</code> error code.</p> <p>The information about the elements is returned in an array of <var>changer_element_status</var> structures. This structure include at least the following fields:</p> <pre>u_int            ces_addr;      /* element address in media changer */
u_char           ces_flags;     /* see CESTATUS definitions below */
u_char           ces_sensecode; /* additional sense code for element */
u_char           ces_sensequal; /* additional sense code qualifier */
u_char           ces_invert;    /* invert bit */
u_char           ces_svalid;    /* source address (ces_source) valid */
u_short          ces_source;    /* source address of medium */
changer_voltag_t ces_pvoltag;   /* primary volume tag */
changer_voltag_t ces_avoltag;   /* alternate volume tag */
u_char           ces_idvalid;   /* ces_scsi_id is valid */
u_char           ces_scsi_id;   /* SCSI id of element (if ces_idvalid is nonzero) */
u_char           ces_lunvalid;  /* ces_scsi_lun is valid */
u_char           ces_scsi_lun;  /* SCSI lun of element (if ces_lunvalid is nonzero) */</pre> <p>The <var>ces_addr</var> field contains the address of the element in the coordinate system of the media changer. It is not used by the driver, and should be used for diagnostic purposes only.</p> <p>The following flags are defined for the <var>ces_flags</var> field:</p> <dl> 
<dt><code>CESTATUS_FULL</code></dt> 
<dd>A medium is present.</dd> 
<dt><code>CESTATUS_IMPEXP</code></dt> 
<dd>The medium has been deposited by the operator (and not by a picker).</dd> 
<dt><code>CESTATUS_EXCEPT</code></dt> 
<dd>The element is in an exceptional state (e.g. invalid barcode label, barcode not yet scanned).</dd> 
<dt><code>CESTATUS_ACCESS</code></dt> 
<dd>The element is accessible by the picker.</dd> 
<dt><code>CESTATUS_EXENAB</code></dt> 
<dd>The element supports medium export.</dd> 
<dt><code>CESTATUS_INENAB</code></dt> 
<dd>The element supports medium import.</dd> </dl> <p>Note that not all flags are valid for all element types.</p> </dd>
</dl> <h2>NOTES</h2>
<p>This version of the <code>ch</code> driver has been tested with a DEC TZ875 (5 slot, one DLT drive) and a Breece Hill Q47 (60 slot, four DLT drives, barcode reader).</p>
<p>Many of the features the <code>ch</code> driver supports are not thoroughly tested due to the fact that the devices available for testing do not support the necessary commands. This is true for alternate volume tags, media flipping, import/export element handling, multiple picker operation and other things.</p> <h2>FILES</h2>
<dl> 
<dt>/dev/ch[0-9]</dt> 
<dd>device entries</dd>
</dl> <h2>DIAGNOSTICS</h2>
<p>If the media changer does not support features requested by the <code>ch</code> driver, it will produce both console error messages and failure return codes to the ioctls described here.</p> <h2>SEE ALSO</h2>
<p>chio(1), cam(4), cd(4), da(4), sa(4)</p> <h2>HISTORY</h2>
<p>The <code>ch</code> driver appeared in 386BSD-0.1.</p> <h2>AUTHORS</h2>
<p>The <code>ch</code> driver was written by Jason R. Thorpe &lt;<a href="mailto:thorpej@and.com">thorpej@and.com</a>&gt; for And Communications, http://www.and.com/. It was added to the system by Stefan Grefen &lt;<a href="mailto:grefen@goofy.zdv.uni-mainz.de">grefen@goofy.zdv.uni-mainz.de</a>&gt; who apparently had such a device. It was ported to CAM by Kenneth Merry &lt;<a href="mailto:ken@FreeBSD.org">ken@FreeBSD.org</a>&gt;. It was updated to support volume tags by Hans Huebner &lt;<a href="mailto:hans@artcom.de">hans@artcom.de</a>&gt;.</p>
