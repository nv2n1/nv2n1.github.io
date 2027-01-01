---

title: "edac(3)"
name: "edac"
section: "3"
letter: "e"
url: "/docs/linux/man/3-edac/"
description: "libedac – EDAC error reporting library"
---

<p>libedac – EDAC error reporting library</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;edac.h&gt;
cc ... -ledac
edac_handle * edac_handle_create (void);
void edac_handle_destroy (edac_handle *edac);
int edac_handle_init (edac_handle *edac);
unsigned int edac_mc_count (edac_handle *edac);
int edac_handle_reset (edac_handle *edac);
int edac_error_totals (edac_handle *edac, struct edac_totals *totals);
edac_mc * edac_next_mc (edac_handle *edac);
int edac_mc_get_info (edac_mc *mc, struct edac_mc_info *info);
edac_mc *edac_next_mc_info (edac_handle *edac,
                            struct edac_mc_info *info);
int edac_mc_reset (struct edac_mc *mc);
edac_csrow * edac_next_csrow (struct edac_mc *mc);
int edac_csrow_get_info (edac_csrow *csrow,
                         struct edac_csrow_info *info);
edac_csrow * edac_next_csrow_info (edac_mc *mc,
                                   struct edac_csrow_info *info);
const char * edac_strerror (edac_handle *edac);
edac_for_each_mc_info (edac_handle *edac, edac_mc *mc,
                       struct edac_csrow_info *info)    { ... }
edac_for_each_csrow_info (edac_mc *mc, edac_csrow *csrow, 
                          struct edac_csrow_info *info) { ... }</code></pre><h2>DESCRIPTION</h2>
<p>The <i>libedac</i> library offers a very simple programming interface to the information exported from in-kernel EDAC (Error Detection and Correction) drivers in sysfs. The <i>edac-util</i>(8) utility uses <i>libedac</i> to report errors in a user-friendly manner from the command line.</p>
<p>EDAC errors for most systems are recorded in sysfs on a per memory controller (MC) basis. Memory controllers are further subdivided by csrow and channel. The <i>libedac</i> library provides a method to loop through multiple MCs, and their corresponding csrows, obtaining information about each component from sysfs along the way. There is also a simple single call to retrieve the total error counts for a given machine.</p>
<p>In order to use <i>libedac</i> an <b>edac_handle</b> must first be opened via the call <b>edac_handle_create</b>(). Once the handle is created, sysfs data can be loaded into the handle with <b>edac_handle_init</b>(). A final call to <b>edac_handle_destroy</b>() will free all memory and open files associated with the edac handle.</p>
<p><b>edac_handle_create</b>() will return <b>NULL</b> on failure to allocate memory.</p>
<p>The <b>edac_strerror</b> function will return a descriptive string representation of the last error for the <i>libedac</i> handle <i>edac</i>.</p>
<p>The <b>edac_error_totals</b>() function will return the total counts of memory and pci errors in the <i>totals</i> structure passed to the function. The <i>totals</i> structure is of type <i>edac_totals</i> which has the form:</p>
 <pre>struct edac_totals {
   unsigned int  ce_total;         /* Total corrected errors   */
   unsigned int  ue_total;         /* Total uncorrected errors */
   unsigned int  pci_parity_total; /* Total PCI Parity errors  */
};</pre> <h2>MEMORY CONTROLLER INFORMATION</h2>
<p>Systems may have one or more memory controllers (MCs) with EDAC information. The number of MCs detected by EDAC drivers may be queried with the <b>edac_mc_count</b>() function, while the <b>edac_next_mc</b> function will return a handle to the next memory controller in the <i>libedac</i> handle´s internal list. This memory controller is represented by the opaque <b>edac_mc</b> type.</p>
<p><b>edac_next_mc</b> will return <b>NULL</b> when there are no further memory controllers to return. Thus the following example code is another method to count all EDAC MCs (assuming the EDAC library handle <i>edac</i> has already been initialized):</p>
 <pre>int i = 0;
edac_mc *mc;
while ((mc = edac_next_mc (edac)))
    i++;
return (i);</pre> <p>To query information about an <b>edac_mc</b>, use the <b>edac_mc_get_info</b> function. This function fills in the given <b>info</b> structure, which is of type <b>edac_mc_info</b>:</p>
 <pre>struct edac_mc_info {
    char           id[];           /* Id of memory controller */
    char           mc_name[];      /* Name of MC              */
    unsigned int   size_mb;        /* Amount of RAM in MB     */
    unsigned int   ce_count;       /* Corrected error count   */
    unsigned int   ce_noinfo_count;/* noinfo Corrected errors */
    unsigned int   ue_count;       /* Uncorrected error count */
    unsigned int   ue_noinfo_count;/* noinfo Uncorrected errors*/
};</pre> <p>The function <b>edac_next_mc_info</b>() can be used to loop through all EDAC memory controllers and obtain MC information in a single call. It is a combined <b>edac_next_mc</b>() and <b>edac_mc_get_info</b>().</p>
<p>The function <b>edac_handle_reset</b>() will reset the internal memory controller iterator in the <i>libedac</i> handle. A subsequent call to <b>edac_next_mc</b>() would thus return the first EDAC MC.</p>
<p>A convenience macro, <b>edac_for_each_mc_info</b>(), is provided which defines a for loop that iterates through all memory controller <br/> objects for a given EDAC handle, returning the MC information in the <i>info</i> structure on each iteration. For example (assuming initialized <i>libedac</i> handle <i>edac</i>):</p>
 <pre>edac_mc *mc;
struct edac_mc_info info;
int count = 0;
edac_for_each_mc_info (edac, mc, info) {
    count++;
    printf (&quot;MC info: id=%s name=%s\n&quot;, info.id, info.mc_name);
}</pre> <h2>CSROW INFORMATION</h2>
<p>Each EDAC memory controller may have one or more <i>csrow</i>s associated with it. Similar to the MC iterator functions described above, the <b>edac_next_csrow</b>() function allows <i>libedac</i> users to loop through all csrows within a given MC. Once the last csrow is reached, the function will return <b>NULL</b>.</p>
<p>The <b>edac_csrow_get_info</b>() function returns information about <b>edac_csrow</b><b> in the </b><b>edac_csrow_info</b> structure, which has the contents:</p>
 <pre>struct edac_csrow_info {
    char          id[];      /* CSROW Identity (e.g. csrow0)  */
    unsigned int  size_mb;   /* CSROW size in MB              */
    unsigned int  ce_count;  /* Total corrected errors        */
    unsigned int  ue_count;  /* Total uncorrected errors      */
    struct edac_channel channel[EDAC_MAX_CHANNELS]; 
};
struct edac_channel {
    int           valid;            /* Is this channel valid */
    unsigned int  ce_count;         /* Corrected error count */
    int           dimm_label_valid; /* Is DIMM label valid?  */
    char          dimm_label[];     /* DIMM name             */
};</pre> <p>The <b>edac_next_csrow_info</b>() function is a combined version of <b>edac_next_csrow</b>() and <b>edac_csrow_get_info</b>() for convenience.</p>
<p>The <b>edac_mc_reset</b>() function is provided to reset the <b>edac_mc</b> internal csrow iterator.</p>
<p>A convenience macro, <b>edac_for_each_csrow_info</b>(), is provided which defines a for loop that iterates through all csrow objects in an EDAC memory controller, returning the csrow information in the <i>info</i> structure on each iteration.</p>
 <h2>EXAMPLES</h2>
<p>Initialize <i>libedac</i> handle:</p>
 <pre>edac_handle *edac;
if (!(edac = edac_handle_create ())) {
    fprintf (stderr, &quot;edac_handle_create: Out of memory!\n&quot;);
    exit (1);
}
if (edac_handle_init (edac) &lt; 0) {
   fprintf (stderr, &quot;Unable to get EDAC data: %s\n&quot;, 
                    edac_strerror (edac));
   exit (1);
}
printf (&quot;EDAC initialized with %d MCs\n&quot;, edac_mc_count (edac));
edac_handle_destroy (edac);</pre> <p>Report all DIMM labels for MC:csrow:channel combinations</p>
 <pre>edac_mc *mc;
edac_csrow *csrow;
struct edac_mc_info mci;
struct edac_csrow_info csi;
edac_for_each_mc_info (ctx-&gt;edac, mc, mci) {
    edac_for_each_csrow_info (mc, csrow, csi) {
        char *label[2] = { &quot;unset&quot;, &quot;unset&quot; };
        if (csi.channel[0].dimm_label_valid)
            label[0] = csi.channel[0].dimm_label;
        if (csi.channel[1].dimm_label_valid)
            label[1] = csi.channel[1].dimm_label;
        printf (&quot;%s:%s:ch0 = %s\n&quot;, mci.id, csi.id, label[0]);
        printf (&quot;%s:%s:ch1 = %s\n&quot;, mci.id, csi.id, label[1]);
    }
}</pre> <h2>SEE ALSO</h2>
<p><b>edac-util</b>(8), <b><a href="/docs/linux/man/8-edac-ctl/">edac-ctl</a></b>(8)</p>
