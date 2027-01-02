---
title: "pappl-printer(3)"
name: "pappl-printer"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pappl-printer/"
description: "pappl-printer – pappl printer functions"
---

<p>pappl-printer – pappl printer functions</p> <h2>LIBRARY</h2>
<p>Printer Application Framework (libpappl, &quot;pkg-config --cflags --libs pappl&quot;)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;pappl/pappl.h&gt;
typedef struct _pappl_printer_s pappl_printer_t;
void
papplPrinterCancelAllJobs(pappl_printer_t *printer);
void
papplPrinterCloseDevice(pappl_printer_t *printer);
pappl_printer_t *
papplPrinterCreate(pappl_system_t *system, int printer_id, const char *printer_name, const char *driver_name, const char *device_id, const char *device_uri);
void
papplPrinterDelete(pappl_printer_t *printer);
pappl_job_t *
papplPrinterFindJob(pappl_printer_t *printer, int job_id);
pappl_contact_t *
papplPrinterGetContact(pappl_printer_t *printer, pappl_contact_t *contact);
const char *
papplPrinterGetDeviceID(pappl_printer_t *printer);
const char *
papplPrinterGetDeviceURI(pappl_printer_t *printer);
char *
papplPrinterGetDNSSDName(pappl_printer_t *printer, char *buffer, size_t bufsize);
ipp_t *
papplPrinterGetDriverAttributes(pappl_printer_t *printer);
pappl_driver_data_t *
papplPrinterGetDriverData(pappl_printer_t *printer, pappl_driver_data_t *data);
const char *
papplPrinterGetDriverName(pappl_printer_t *printer);
char *
papplPrinterGetGeoLocation(pappl_printer_t *printer, char *buffer, size_t bufsize);
int
papplPrinterGetID(pappl_printer_t *printer);
int
papplPrinterGetImpressionsCompleted(pappl_printer_t *printer);
char *
papplPrinterGetLocation(pappl_printer_t *printer, char *buffer, size_t bufsize);
int
papplPrinterGetMaxActiveJobs(pappl_printer_t *printer);
int
papplPrinterGetMaxCompletedJobs(pappl_printer_t *printer);
const char *
papplPrinterGetName(pappl_printer_t *printer);
int
papplPrinterGetNextJobID(pappl_printer_t *printer);
int
papplPrinterGetNumberOfActiveJobs(pappl_printer_t *printer);
int
papplPrinterGetNumberOfCompletedJobs(pappl_printer_t *printer);
int
papplPrinterGetNumberOfJobs(pappl_printer_t *printer);
char *
papplPrinterGetOrganization(pappl_printer_t *printer, char *buffer, size_t bufsize);
char *
papplPrinterGetOrganizationalUnit(pappl_printer_t *printer, char *buffer, size_t bufsize);
char *
papplPrinterGetPrintGroup(pappl_printer_t *printer, char *buffer, size_t bufsize);
pappl_preason_t
papplPrinterGetReasons(pappl_printer_t *printer);
ipp_pstate_t
papplPrinterGetState(pappl_printer_t *printer);
int
papplPrinterGetSupplies(pappl_printer_t *printer, int max_supplies, pappl_supply_t *supplies);
pappl_system_t *
papplPrinterGetSystem(pappl_printer_t *printer);
void
papplPrinterIterateActiveJobs(pappl_printer_t *printer, pappl_job_cb_t cb, void *data, int first_index, int limit);
void
papplPrinterIterateAllJobs(pappl_printer_t *printer, pappl_job_cb_t cb, void *data, int first_index, int limit);
void
papplPrinterIterateCompletedJobs(pappl_printer_t *printer, pappl_job_cb_t cb, void *data, int first_index, int limit);
pappl_device_t *
papplPrinterOpenDevice(pappl_printer_t *printer);
void
papplPrinterPause(pappl_printer_t *printer);
void
papplPrinterResume(pappl_printer_t *printer);
void
papplPrinterSetContact(pappl_printer_t *printer, pappl_contact_t *contact);
void
papplPrinterSetDNSSDName(pappl_printer_t *printer, const char *value);
void
papplPrinterSetDriverData(pappl_printer_t *printer, pappl_driver_data_t *data, ipp_t *attrs);
void
papplPrinterSetDriverDefaults(pappl_printer_t *printer, pappl_driver_data_t *data);
void
papplPrinterSetGeoLocation(pappl_printer_t *printer, const char *value);
void
papplPrinterSetImpressionsCompleted(pappl_printer_t *printer, int add);
void
papplPrinterSetLocation(pappl_printer_t *printer, const char *value);
void
papplPrinterSetMaxActiveJobs(pappl_printer_t *printer, int max_active_jobs);
void
papplPrinterSetMaxCompletedJobs(pappl_printer_t *printer, int max_completed_jobs);
void
papplPrinterSetNextJobID(pappl_printer_t *printer, int next_job_id);
void
papplPrinterSetOrganization(pappl_printer_t *printer, const char *value);
void
papplPrinterSetOrganizationalUnit(pappl_printer_t *printer, const char *value);
void
papplPrinterSetPrintGroup(pappl_printer_t *printer, const char *value);
void
papplPrinterSetReadyMedia(pappl_printer_t *printer, int num_ready, pappl_media_col_t *ready);
void
papplPrinterSetReasons(pappl_printer_t *printer, pappl_preason_t add, pappl_preason_t remove);
void
papplPrinterSetSupplies(pappl_printer_t *printer, int num_supplies, pappl_supply_t *supplies);
void
papplPrinterSetUSB(pappl_printer_t *printer, unsigned vendor_id, unsigned product_id, pappl_uoptions_t options);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>PAPPL</b> printer functions provide access to the printer object. Printers are created and deleted by the printer application while the life cycle of the <b>pappl_printer_t</b> objects are managed automatically by the system object for the printer application.</p>
<p>The <b>papplPrinterCreate</b> function creates a new printer while the <b>papplPrinterDelete</b> function deletes a printer.</p>
<p>The <b>papplPrinterPause</b> function stops a printer while the <b>papplPrinterResume</b> function starts a printer.</p>
<p>The <b>papplPrinterGet</b> functions get the current values associated with a printer while the <b>papplPrinterSet</b> functions set the current values associated with a printer.</p>
<p>The <b>papplPrinterCancelAddJobs, papplPrinterFindJob,</b> <b>papplPrinterGetNumberOfActiveJobs, papplPrinterGetNumberOfCompletedJobs,</b> <b>papplPrinterGetNumberOfJobs, papplPrinterIterateActiveJobs,</b> <b>papplPrinterIterateAllJobs,</b> and <b>papplPrinterIterateCompletedJobs</b> functions provide access to the jobs queued on a printer.</p>
<p>The <b>papplPrinterOpenDevice</b> function provides access to the device associated with a printer when it is not processing a job. The device must be later closed using the <b>papplPrinterCloseDevice</b> function so that the printer can resume job processing.</p> <h2>ENUMERATIONS</h2> <h3>pappl_color_mode_e</h3>
<p>IPP &quot;print-color-mode&quot; bit values</p>
<dl> 
<dt>PAPPL_COLOR_MODE_AUTO</dt> 
<dd>´auto' - Automatic color/monochrome print mode</dd> 
<dt>PAPPL_COLOR_MODE_AUTO_MONOCHROME</dt> 
<dd>´auto-monochrome' - Automatic monochrome/process monochrome print mode</dd> 
<dt>PAPPL_COLOR_MODE_BI_LEVEL</dt> 
<dd>´bi-level' - B&amp;W (threshold) print mode</dd> 
<dt>PAPPL_COLOR_MODE_COLOR</dt> 
<dd>´color' - Full color print mode</dd> 
<dt>PAPPL_COLOR_MODE_MONOCHROME</dt> 
<dd>´monochrome' - Grayscale print mode using 1 color</dd> 
<dt>PAPPL_COLOR_MODE_PROCESS_MONOCHROME</dt> 
<dd>´process-monochrome' - Grayscale print mode using multiple colors</dd>
</dl> <h3>pappl_content_e</h3>
<p>IPP &quot;print-content-optimize&quot; bit values</p>
<dl> 
<dt>PAPPL_CONTENT_AUTO</dt> 
<dd>´auto': Automatically determine content</dd> 
<dt>PAPPL_CONTENT_GRAPHIC</dt> 
<dd>´graphic': Optimize for vector graphics</dd> 
<dt>PAPPL_CONTENT_PHOTO</dt> 
<dd>´photo': Optimize for photos/continuous tone images</dd> 
<dt>PAPPL_CONTENT_TEXT</dt> 
<dd>´text': Optimize for text</dd> 
<dt>PAPPL_CONTENT_TEXT_AND_GRAPHIC</dt> 
<dd>´text-and-graphic': Optimize for text and vector graphics</dd>
</dl> <h3>pappl_duplex_e</h3>
<p>Duplex printing support</p>
<dl> 
<dt>PAPPL_DUPLEX_FLIPPED</dt> 
<dd>Duplex with flipped back sides</dd> 
<dt>PAPPL_DUPLEX_MANUAL_TUMBLE</dt> 
<dd>Duplex with back side rotated 180 degrees for short-edge duplex</dd> 
<dt>PAPPL_DUPLEX_NONE</dt> 
<dd>No duplex printing support</dd> 
<dt>PAPPL_DUPLEX_NORMAL</dt> 
<dd>Duplex with normal back sides</dd> 
<dt>PAPPL_DUPLEX_ROTATED</dt> 
<dd>Duplex with back side rotated 180 degrees for long-edge duplex</dd>
</dl> <h3>pappl_finishings_e</h3>
<p>IPP &quot;finishings&quot; bit values</p>
<dl> 
<dt>PAPPL_FINISHINGS_NONE</dt> 
<dd>´none'</dd> 
<dt>PAPPL_FINISHINGS_PUNCH</dt> 
<dd>´punch'</dd> 
<dt>PAPPL_FINISHINGS_STAPLE</dt> 
<dd>´staple'</dd> 
<dt>PAPPL_FINISHINGS_TRIM</dt> 
<dd>´trim'</dd>
</dl> <h3>pappl_identify_actions_e</h3>
<p>IPP &quot;identify-actions&quot; bit values</p>
<dl> 
<dt>PAPPL_IDENTIFY_ACTIONS_DISPLAY</dt> 
<dd>´display': Display a message</dd> 
<dt>PAPPL_IDENTIFY_ACTIONS_FLASH</dt> 
<dd>´flash': Flash the display or a light</dd> 
<dt>PAPPL_IDENTIFY_ACTIONS_NONE</dt> 
<dd>No actions</dd> 
<dt>PAPPL_IDENTIFY_ACTIONS_SOUND</dt> 
<dd>´sound': Make a sound</dd> 
<dt>PAPPL_IDENTIFY_ACTIONS_SPEAK</dt> 
<dd>´speak': Speak a message</dd>
</dl> <h3>pappl_kind_e</h3>
<p>IPP &quot;printer-kind&quot; bit values</p>
<dl> 
<dt>PAPPL_KIND_DISC</dt> 
<dd>´disc'</dd> 
<dt>PAPPL_KIND_DOCUMENT</dt> 
<dd>´document'</dd> 
<dt>PAPPL_KIND_ENVELOPE</dt> 
<dd>´envelope'</dd> 
<dt>PAPPL_KIND_LABEL</dt> 
<dd>´label'</dd> 
<dt>PAPPL_KIND_LARGE_FORMAT</dt> 
<dd>´large-format'</dd> 
<dt>PAPPL_KIND_PHOTO</dt> 
<dd>´photo'</dd> 
<dt>PAPPL_KIND_POSTCARD</dt> 
<dd>´postcard'</dd> 
<dt>PAPPL_KIND_RECEIPT</dt> 
<dd>´receipt'</dd> 
<dt>PAPPL_KIND_ROLL</dt> 
<dd>´roll'</dd>
</dl> <h3>pappl_label_mode_e</h3>
<p>IPP &quot;label-mode-xxx&quot; bit values</p>
<dl> 
<dt>PAPPL_LABEL_MODE_APPLICATOR</dt> 
<dd>´applicator'</dd> 
<dt>PAPPL_LABEL_MODE_CUTTER</dt> 
<dd>´cutter'</dd> 
<dt>PAPPL_LABEL_MODE_CUTTER_DELAYED</dt> 
<dd>´cutter-delayed'</dd> 
<dt>PAPPL_LABEL_MODE_KIOSK</dt> 
<dd>´kiosk'</dd> 
<dt>PAPPL_LABEL_MODE_PEEL_OFF</dt> 
<dd>´peel-off'</dd> 
<dt>PAPPL_LABEL_MODE_PEEL_OFF_PREPEEL</dt> 
<dd>´peel-off-prepeel'</dd> 
<dt>PAPPL_LABEL_MODE_REWIND</dt> 
<dd>´rewind'</dd> 
<dt>PAPPL_LABEL_MODE_RFID</dt> 
<dd>´rfid'</dd> 
<dt>PAPPL_LABEL_MODE_TEAR_OFF</dt> 
<dd>´tear-off'</dd>
</dl> <h3>pappl_media_tracking_e</h3>
<p>IPP &quot;media-tracking&quot; bit values</p>
<dl> 
<dt>PAPPL_MEDIA_TRACKING_CONTINUOUS</dt> 
<dd>´continuous'</dd> 
<dt>PAPPL_MEDIA_TRACKING_GAP</dt> 
<dd>´gap'</dd> 
<dt>PAPPL_MEDIA_TRACKING_MARK</dt> 
<dd>´mark'</dd> 
<dt>PAPPL_MEDIA_TRACKING_WEB</dt> 
<dd>´web'</dd>
</dl> <h3>pappl_preason_e</h3>
<p>IPP &quot;printer-state-reasons&quot; bit values</p>
<dl> 
<dt>PAPPL_PREASON_COVER_OPEN</dt> 
<dd>´cover-open'</dd> 
<dt>PAPPL_PREASON_DEVICE_STATUS</dt> 
<dd>Supported <i>papplDeviceGetStatus</i> bits</dd> 
<dt>PAPPL_PREASON_DOOR_OPEN</dt> 
<dd>´door-open'</dd> 
<dt>PAPPL_PREASON_IDENTIFY_PRINTER_REQUESTED</dt> 
<dd>´identify-printer-requested'</dd> 
<dt>PAPPL_PREASON_INPUT_TRAY_MISSING</dt> 
<dd>´input-tray-missing'</dd> 
<dt>PAPPL_PREASON_MARKER_SUPPLY_EMPTY</dt> 
<dd>´marker-supply-empty'</dd> 
<dt>PAPPL_PREASON_MARKER_SUPPLY_LOW</dt> 
<dd>´marker-supply-low'</dd> 
<dt>PAPPL_PREASON_MARKER_WASTE_ALMOST_FULL</dt> 
<dd>´marker-waste-almost-full'</dd> 
<dt>PAPPL_PREASON_MARKER_WASTE_FULL</dt> 
<dd>´marker-waste-full'</dd> 
<dt>PAPPL_PREASON_MEDIA_EMPTY</dt> 
<dd>´media-empty'</dd> 
<dt>PAPPL_PREASON_MEDIA_JAM</dt> 
<dd>´media-jam'</dd> 
<dt>PAPPL_PREASON_MEDIA_LOW</dt> 
<dd>´media-low'</dd> 
<dt>PAPPL_PREASON_MEDIA_NEEDED</dt> 
<dd>´media-needed'</dd> 
<dt>PAPPL_PREASON_NONE</dt> 
<dd>´none'</dd> 
<dt>PAPPL_PREASON_OFFLINE</dt> 
<dd>´offline'</dd> 
<dt>PAPPL_PREASON_OTHER</dt> 
<dd>´other'</dd> 
<dt>PAPPL_PREASON_SPOOL_AREA_FULL</dt> 
<dd>´spool-area-full'</dd> 
<dt>PAPPL_PREASON_TONER_EMPTY</dt> 
<dd>´toner-empty'</dd> 
<dt>PAPPL_PREASON_TONER_LOW</dt> 
<dd>´toner-low'</dd>
</dl> <h3>pappl_raster_type_e</h3>
<p>IPP &quot;pwg-raster-document-type-supported&quot; bit values</p>
<dl> 
<dt>PAPPL_PWG_RASTER_TYPE_ADOBE_RGB_16</dt> 
<dd>16-bit per component AdobeRGB</dd> 
<dt>PAPPL_PWG_RASTER_TYPE_ADOBE_RGB_8</dt> 
<dd>8-bit per component AdobeRGB</dd> 
<dt>PAPPL_PWG_RASTER_TYPE_BLACK_1</dt> 
<dd>1-bit (device) black</dd> 
<dt>PAPPL_PWG_RASTER_TYPE_BLACK_16</dt> 
<dd>16-bit (device) black</dd> 
<dt>PAPPL_PWG_RASTER_TYPE_BLACK_8</dt> 
<dd>8-bit (device) black</dd> 
<dt>PAPPL_PWG_RASTER_TYPE_CMYK_16</dt> 
<dd>16-bit per component (device) CMYK</dd> 
<dt>PAPPL_PWG_RASTER_TYPE_CMYK_8</dt> 
<dd>8-bit per component (device) CMYK</dd> 
<dt>PAPPL_PWG_RASTER_TYPE_NONE</dt> 
<dd>Do not force a particular raster type</dd> 
<dt>PAPPL_PWG_RASTER_TYPE_RGB_16</dt> 
<dd>16-bit per component (device) RGB</dd> 
<dt>PAPPL_PWG_RASTER_TYPE_RGB_8</dt> 
<dd>8-bit per component (device) RGB</dd> 
<dt>PAPPL_PWG_RASTER_TYPE_SGRAY_16</dt> 
<dd>16-bit grayscale with 2.2 gamma</dd> 
<dt>PAPPL_PWG_RASTER_TYPE_SGRAY_8</dt> 
<dd>8-bit grayscale with 2.2 gamma</dd> 
<dt>PAPPL_PWG_RASTER_TYPE_SRGB_16</dt> 
<dd>16-bit per component sRGB</dd> 
<dt>PAPPL_PWG_RASTER_TYPE_SRGB_8</dt> 
<dd>8-bit per component sRGB</dd>
</dl> <h3>pappl_scaling_e</h3>
<p>IPP &quot;print-scaling&quot; bit values</p>
<dl> 
<dt>PAPPL_SCALING_AUTO</dt> 
<dd>´auto': Scale to fit (non-borderless) or fill (borderless) if larger, otherwise center</dd> 
<dt>PAPPL_SCALING_AUTO_FIT</dt> 
<dd>´auto-fit': Scale to fit if larger, otherwise center</dd> 
<dt>PAPPL_SCALING_FILL</dt> 
<dd>´fill': Scale to fill the media</dd> 
<dt>PAPPL_SCALING_FIT</dt> 
<dd>´fit': Scale to fit within margins</dd> 
<dt>PAPPL_SCALING_NONE</dt> 
<dd>´none': No scaling (center/crop)</dd>
</dl> <h3>pappl_sides_e</h3>
<p>IPP &quot;sides&quot; bit values</p>
<dl> 
<dt>PAPPL_SIDES_ONE_SIDED</dt> 
<dd>´one-sided'</dd> 
<dt>PAPPL_SIDES_TWO_SIDED_LONG_EDGE</dt> 
<dd>´two-sided-long-edge'</dd> 
<dt>PAPPL_SIDES_TWO_SIDED_SHORT_EDGE</dt> 
<dd>´two-sided-short-edge'</dd>
</dl> <h3>pappl_uoptions_e</h3>
<p>USB gadget options</p>
<dl> 
<dt>PAPPL_UOPTIONS_ETHERNET</dt> 
<dd>Include USB ethernet gadget</dd> 
<dt>PAPPL_UOPTIONS_NONE</dt> 
<dd>No options (just USB printer)</dd> 
<dt>PAPPL_UOPTIONS_SERIAL</dt> 
<dd>Include USB serial gadget</dd> 
<dt>PAPPL_UOPTIONS_STORAGE</dt> 
<dd>Include USB mass storage gadget</dd> 
<dt>PAPPL_UOPTIONS_STORAGE_READONLY</dt> 
<dd>USB mass storage gadget is read-only</dd> 
<dt>PAPPL_UOPTIONS_STORAGE_REMOVABLE</dt> 
<dd>USB mass storage gadget is removable</dd>
</dl> <h2>FUNCTIONS</h2> <h3>papplPrinterCancelAllJobs</h3>
<p>Cancel all jobs on the printer.</p>

<pre>void papplPrinterCancelAllJobs (
    pappl_printer_t *printer
);</pre>
<p>This function cancels all jobs on the printer. If any job is currently being printed, it will be stopped at a convenient time (usually the end of a page) so that the printer will be left in a known state.</p> <h3>papplPrinterCloseDevice</h3>
<p>Close the device associated with the printer.</p>

<pre>void papplPrinterCloseDevice (
    pappl_printer_t *printer
);</pre>
<p>This function closes the device for a printer. The device must have been previously opened using the <i>papplPrinterOpenDevice</i> function.</p> <h3>papplPrinterCreate</h3>
<p>Create a new printer.</p>

<pre>pappl_printer_t * papplPrinterCreate (
    pappl_system_t *system,
    int printer_id,
    const char *printer_name,
    const char *driver_name,
    const char *device_id,
    const char *device_uri
);</pre>
<p>This function creates a new printer (service) on the specified system. The &quot;type&quot; argument specifies the type of service to create and must currently be the value <b>PAPPL_SERVICE_TYPE_PRINT</b>.</p>
<p>The &quot;printer_id&quot; argument specifies a positive integer identifier that is unique to the system. If you specify a value of <b>0</b> a new identifier will be assigned.</p>
<p>The &quot;driver_name&quot; argument specifies a named driver for the printer, from the list of drivers registered with the <i>papplSystemSetPrinterDrivers</i> function.</p>
<p>The &quot;device_id&quot; and &quot;device_uri&quot; arguments specify the IEEE-1284 device ID and device URI strings for the printer.</p>
<p>On error, this function sets the <b>errno</b> variable to one of the following values:</p>
<ul> <li><b>EEXIST</b>: A printer with the specified name already exists.</li> <li><b>EINVAL</b>: Bad values for the arguments were specified.</li> <li><b>EIO</b>: The driver callback failed.</li> <li><b>ENOENT</b>: No driver callback has been set.</li> <li><b>ENOMEM</b>: Ran out of memory.&lt;/li&gt; &lt;/ul&gt;</li>
</ul> <h3>papplPrinterDelete</h3>
<p>Delete a printer.</p>

<pre>void papplPrinterDelete (
    pappl_printer_t *printer
);</pre>
<p>This function deletes a printer from a system, freeing all memory and canceling all jobs as needed.</p> <h3>papplPrinterDisable</h3>
<p>Stop accepting jobs on a printer.</p>

<pre>void papplPrinterDisable (
    pappl_printer_t *printer
);</pre>
<p>This function stops accepting jobs on a printer.</p> <h3>papplPrinterEnable</h3>
<p>Start accepting jobs on a printer.</p>

<pre>void papplPrinterEnable (
    pappl_printer_t *printer
);</pre>
<p>This function starts accepting jobs on a printer.</p> <h3>papplPrinterGetContact</h3>
<p>Get the &quot;printer-contact&quot; value.</p>

<pre>pappl_contact_t * papplPrinterGetContact (
    pappl_printer_t *printer,
    pappl_contact_t *contact
);</pre>
<p>This function copies the current printer contact information to the buffer pointed to by the &quot;contact&quot; argument.</p> <h3>papplPrinterGetDNSSDName</h3>
<p>Get the current DNS-SD service name.</p>

<pre>char * papplPrinterGetDNSSDName (
    pappl_printer_t *printer,
    char *buffer,
    size_t bufsize
);</pre>
<p>This function copies the current DNS-SD service name to the buffer pointed to by the &quot;buffer&quot; argument.</p> <h3>papplPrinterGetDeviceID</h3>
<p>Get the IEEE-1284 device ID of the printer.</p>

<pre>const char * papplPrinterGetDeviceID (
    pappl_printer_t *printer
);</pre>
<p>This function returns the IEEE-1284 device ID of the printer.</p> <h3>papplPrinterGetDeviceURI</h3>
<p>Get the URI of the device associated with the <br/> printer.</p>

<pre>const char * papplPrinterGetDeviceURI (
    pappl_printer_t *printer
);</pre>
<p>This function returns the device URI for the printer.</p> <h3>papplPrinterGetDriverAttributes</h3>
<p>Get a copy of the current driver <br/> attributes.</p>

<pre>ipp_t * papplPrinterGetDriverAttributes (
    pappl_printer_t *printer
);</pre>
<p>This function returns a copy the current driver attributes. Use the <b>ippDelete</b> function to free the memory used for the attributes when you are done.</p> <h3>papplPrinterGetDriverData</h3>
<p>Get the current print driver data.</p>

<pre>pappl_pr_driver_data_t * papplPrinterGetDriverData (
    pappl_printer_t *printer,
    pappl_pr_driver_data_t *data
);</pre>
<p>This function copies the current print driver data, defaults, and ready (loaded) media information into the specified buffer.</p> <h3>papplPrinterGetDriverName</h3>
<p>Get the driver name for a printer.</p>

<pre>const char * papplPrinterGetDriverName (
    pappl_printer_t *printer
);</pre>
<p>This function returns the driver name for the printer.</p> <h3>papplPrinterGetGeoLocation</h3>
<p>Get the current geo-location as a &quot;geo:&quot; <br/> URI.</p>

<pre>char * papplPrinterGetGeoLocation (
    pappl_printer_t *printer,
    char *buffer,
    size_t bufsize
);</pre>
<p>This function copies the currently configured geographic location as a &quot;geo:&quot; URI to the buffer pointed to by the &quot;buffer&quot; argument.</p> <h3>papplPrinterGetID</h3>
<p>Get the printer ID.</p>

<pre>int  papplPrinterGetID (
    pappl_printer_t *printer
);</pre>
<p>This function returns the printer's unique positive integer identifier.</p> <h3>papplPrinterGetImpressionsCompleted</h3>
<p>Get the number of impressions <br/> (sides) that have been printed.</p>

<pre>int  papplPrinterGetImpressionsCompleted (
    pappl_printer_t *printer
);</pre>
<p>This function returns the number of impressions that have been printed. An impression is one side of an output page.</p> <h3>papplPrinterGetLocation</h3>
<p>Get the location string.</p>

<pre>char * papplPrinterGetLocation (
    pappl_printer_t *printer,
    char *buffer,
    size_t bufsize
);</pre>
<p>This function copies the printer's human-readable location to the buffer pointed to by the &quot;buffer&quot; argument.</p> <h3>papplPrinterGetMaxActiveJobs</h3>
<p>Get the maximum number of active (queued) <br/> jobs allowed by the printer.</p>

<pre>int  papplPrinterGetMaxActiveJobs (
    pappl_printer_t *printer
);</pre>
<p>This function returns the maximum number of active jobs that the printer supports, as configured by the <i>papplPrinterSetMaxActiveJobs</i> function.</p> <h3>papplPrinterGetMaxCompletedJobs</h3>
<p>Get the maximum number of jobs retained <br/> for history by the printer.</p>

<pre>int  papplPrinterGetMaxCompletedJobs (
    pappl_printer_t *printer
);</pre>
<p>This function returns the maximum number of jobs that are retained in the job history as configured by the <i>papplPrinterSetMaxCompletedJobs</i> function.</p> <h3>papplPrinterGetMaxPreservedJobs</h3>
<p>Get the maximum number of jobs <br/> preserved by the printer.</p>

<pre>int  papplPrinterGetMaxPreservedJobs (
    pappl_printer_t *printer
);</pre>
<p>This function returns the maximum number of jobs that are retained (including document data) in the job history as configured by the <i>papplPrinterSetMaxPreservedJobs</i> function.</p> <h3>papplPrinterGetName</h3>
<p>Get the printer name.</p>

<pre>const char * papplPrinterGetName (
    pappl_printer_t *printer
);</pre>
<p>This function returns the printer's human-readable name.</p> <h3>papplPrinterGetNextJobID</h3>
<p>Get the next job ID.</p>

<pre>int  papplPrinterGetNextJobID (
    pappl_printer_t *printer
);</pre>
<p>This function returns the positive integer identifier that will be used for the next job that is created.</p> <h3>papplPrinterGetNumberOfActiveJobs</h3>
<p>Get the number of active print jobs.</p>

<pre>int  papplPrinterGetNumberOfActiveJobs (
    pappl_printer_t *printer
);</pre>
<p>This function returns the number of print jobs that are either printing or waiting to be printed.</p> <h3>papplPrinterGetNumberOfCompletedJobs</h3>
<p>Get the number of completed print <br/> jobs.</p>

<pre>int  papplPrinterGetNumberOfCompletedJobs (
    pappl_printer_t *printer
);</pre>
<p>This function returns the number of print jobs that have been aborted, canceled, or completed.</p> <h3>papplPrinterGetNumberOfJobs</h3>
<p>Get the total number of print jobs.</p>

<pre>int  papplPrinterGetNumberOfJobs (
    pappl_printer_t *printer
);</pre>
<p>This function returns the number of print jobs that are printing, waiting to be printed, have been aborted, have been canceled, or have completed.</p> <h3>papplPrinterGetOrganization</h3>
<p>Get the organization name.</p>

<pre>char * papplPrinterGetOrganization (
    pappl_printer_t *printer,
    char *buffer,
    size_t bufsize
);</pre>
<p>This function copies the printer's organization name to the buffer pointed to by the &quot;buffer&quot; argument.</p> <h3>papplPrinterGetOrganizationalUnit</h3>
<p>Get the organizational unit name.</p>

<pre>char * papplPrinterGetOrganizationalUnit (
    pappl_printer_t *printer,
    char *buffer,
    size_t bufsize
);</pre>
<p>This function copies the printer's organizational unit name to the buffer pointed to by the &quot;buffer&quot; argument.</p> <h3>papplPrinterGetPath</h3>
<p>Get the URL path for a printer web page.</p>

<pre>char * papplPrinterGetPath (
    pappl_printer_t *printer,
    const char *subpath,
    char *buffer,
    size_t bufsize
);</pre>
<p>This function generates and returns the URL path for the printer's web page. The &quot;subpath&quot; argument specifies an optional sub-path for a specific printer web page.</p> <h3>papplPrinterGetPrintGroup</h3>
<p>Get the print authorization group, if any.</p>

<pre>char * papplPrinterGetPrintGroup (
    pappl_printer_t *printer,
    char *buffer,
    size_t bufsize
);</pre>
<p>This function copies the printer's authorization group name to the buffer pointed to by the &quot;buffer&quot; argument.</p> <h3>papplPrinterGetReasons</h3>
<p>Get the current &quot;printer-state-reasons&quot; bit values.</p>

<pre>pappl_preason_t  papplPrinterGetReasons (
    pappl_printer_t *printer
);</pre>
<p>This function returns the current printer state reasons bitfield, which can be updated by the printer driver and/or by the <i>papplPrinterSetReasons</i> function.</p> <h3>papplPrinterGetState</h3>
<p>Get the current &quot;printer-state&quot; value.</p>

<pre>ipp_pstate_t  papplPrinterGetState (
    pappl_printer_t *printer
);</pre>
<p>This function returns the current printer state as an enumeration:</p>
<ul> <li><b>IPP_PSTATE_IDLE</b>: The printer is idle and has no jobs to process.</li> <li><b>IPP_PSTATE_PROCESSING</b>: The printer is processing a job and/or producing <br/> output.</li> <li><b>IPP_PSTATE_STOPPED</b>: The printer is stopped for maintenance.&lt;/li&gt; &lt;/ul&gt;</li>
</ul> <h3>papplPrinterGetSupplies</h3>
<p>Get the current &quot;printer-supplies&quot; values.</p>

<pre>int  papplPrinterGetSupplies (
    pappl_printer_t *printer,
    int max_supplies,
    pappl_supply_t *supplies
);</pre>
<p>This function copies the current printer supply values to the specified array. The &quot;max_supplies&quot; and &quot;supplies&quot; arguments can be <b>0</b> and <b>NULL</b> to query the number of supplies used.</p>
<p>The return value is the actual number of supplies used by the printer, regardless of the size of the array.</p> <h3>papplPrinterGetSystem</h3>
<p>Get the system associated with the printer.</p>

<pre>pappl_system_t * papplPrinterGetSystem (
    pappl_printer_t *printer
);</pre>
<p>This function returns a pointer to the system object that contains the printer.</p> <h3>papplPrinterHoldNewJobs</h3>
<p>Hold new jobs for printing.</p>

<pre>bool  papplPrinterHoldNewJobs (
    pappl_printer_t *printer
);</pre>
<p>This function holds any new jobs for printing and is typically used prior to performing printer maintenance. Existing jobs will finish printing but new jobs will be held until you call <i>papplPrinterReleaseHeldNewJobs</i>.</p> <h3>papplPrinterIsAcceptingJobs</h3>
<p>Return whether the printer is accepting jobs.</p>

<pre>bool  papplPrinterIsAcceptingJobs (
    pappl_printer_t *printer
);</pre>
<p>This function returns a boolean value indicating whether a printer is accepting jobs.</p> <h3>papplPrinterIsDeleted</h3>
<p>Return whether a printer is in the process of being deleted.</p>

<pre>bool  papplPrinterIsDeleted (
    pappl_printer_t *printer
);</pre>
<p>This function returns a boolean value indicating whether a printer is being deleted.</p> <h3>papplPrinterIsHoldingNewJobs</h3>
<p>Return whether the printer is holding new jobs.</p>

<pre>bool  papplPrinterIsHoldingNewJobs (
    pappl_printer_t *printer
);</pre>
<p>This function returns a boolean value indicating whether a printer is holding new jobs.</p> <h3>papplPrinterIterateActiveJobs</h3>
<p>Iterate over the active jobs.</p>

<pre>void papplPrinterIterateActiveJobs (
    pappl_printer_t *printer,
    pappl_job_cb_t cb,
    void *data,
    int job_index,
    int limit
);</pre>
<p>This function iterates over jobs that are either printing or waiting to be printed. The specified callback &quot;cb&quot; will be called once per job with the data pointer &quot;data&quot;.</p>
<p>The &quot;job_index&quot; argument specifies the first job in the list to iterate, where <b>1</b> is the first job, etc. The &quot;limit&quot; argument specifies the maximum number of jobs to iterate - use <b>0</b> to iterate an unlimited number of jobs.</p> <h3>papplPrinterIterateAllJobs</h3>
<p>Iterate over all the jobs.</p>

<pre>void papplPrinterIterateAllJobs (
    pappl_printer_t *printer,
    pappl_job_cb_t cb,
    void *data,
    int job_index,
    int limit
);</pre>
<p>This function iterates over all jobs. The specified callback &quot;cb&quot; will be called once per job with the data pointer &quot;data&quot;.</p>
<p>The &quot;job_index&quot; argument specifies the first job in the list to iterate, where <b>1</b> is the first job, etc. The &quot;limit&quot; argument specifies the maximum number of jobs to iterate - use <b>0</b> to iterate an unlimited number of jobs.</p> <h3>papplPrinterIterateCompletedJobs</h3>
<p>Iterate over the completed jobs.</p>

<pre>void papplPrinterIterateCompletedJobs (
    pappl_printer_t *printer,
    pappl_job_cb_t cb,
    void *data,
    int job_index,
    int limit
);</pre>
<p>This function iterates over jobs that are aborted, canceled, or completed. The specified callback &quot;cb&quot; will be called once per job with the data pointer &quot;data&quot;.</p>
<p>The &quot;job_index&quot; argument specifies the first job in the list to iterate, where <b>1</b> is the first job, etc. The &quot;limit&quot; argument specifies the maximum number of jobs to iterate - use <b>0</b> to iterate an unlimited number of jobs.</p> <h3>papplPrinterOpenDevice</h3>
<p>Open the device associated with a printer.</p>

<pre>pappl_device_t * papplPrinterOpenDevice (
    pappl_printer_t *printer
);</pre>
<p>This function opens the printer's device. <b>NULL</b> is returned if the device is already in use, for example while a job is being printed.</p>
<p>The returned device must be closed using the <i>papplPrinterCloseDevice</i> function.</p> <h3>papplPrinterOpenFile</h3>
<p>Create or open a file for a printer.</p>

<pre>int  papplPrinterOpenFile (
    pappl_printer_t *printer,
    char *fname,
    size_t fnamesize,
    const char *directory,
    const char *resname,
    const char *ext,
    const char *mode
);</pre>
<p>This function creates, opens, or removes a file for a printer. The &quot;fname&quot; and &quot;fnamesize&quot; arguments specify the location and size of a buffer to store the printer filename, which incorporates the &quot;directory&quot;, printer ID, resource name, and &quot;ext&quot; values. The resource name is &quot;sanitized&quot; to only contain alphanumeric characters.</p>
<p>The &quot;mode&quot; argument is &quot;r&quot; to read an existing printer file, &quot;w&quot; to write a new printer file, or &quot;x&quot; to remove an existing printer file. New files are created with restricted permissions for security purposes.</p>
<p>For the &quot;r&quot; and &quot;w&quot; modes, the return value is the file descriptor number on success or <b>-1</b> on error. For the &quot;x&quot; mode, the return value is <b>0</b> on success and <b>-1</b> on error. The <b>errno</b> variable is set appropriately on error.</p> <h3>papplPrinterPause</h3>
<p>Pause (stop) a printer.</p>

<pre>void papplPrinterPause (
    pappl_printer_t *printer
);</pre>
<p>This function pauses a printer. If the printer is currently processing (printing) a job, it will be completed before the printer is stopped.</p> <h3>papplPrinterReleaseHeldNewJobs</h3>
<p>Release any previously held jobs for printing.</p>

<pre>bool  papplPrinterReleaseHeldNewJobs (
    pappl_printer_t *printer,
    const char *username
);</pre>
<p>This function releases all jobs that were previously held due to a prior call to <i>papplPrinterHoldNewJobs</i>.</p> <h3>papplPrinterResume</h3>
<p>Resume (start) a printer.</p>

<pre>void papplPrinterResume (
    pappl_printer_t *printer
);</pre>
<p>This function resumes a printer and starts processing any pending jobs.</p> <h3>papplPrinterSetContact</h3>
<p>Set the &quot;printer-contact&quot; value.</p>

<pre>void papplPrinterSetContact (
    pappl_printer_t *printer,
    pappl_contact_t *contact
);</pre>
<p>This function sets the printer's contact information.</p> <h3>papplPrinterSetDNSSDName</h3>
<p>Set the DNS-SD service name.</p>

<pre>void papplPrinterSetDNSSDName (
    pappl_printer_t *printer,
    const char *value
);</pre>
<p>This function sets the printer's DNS-SD service name. If <b>NULL</b>, the printer will stop advertising the printer.</p> <h3>papplPrinterSetDriverData</h3>
<p>Set the driver data.</p>

<pre>bool  papplPrinterSetDriverData (
    pappl_printer_t *printer,
    pappl_pr_driver_data_t *data,
    ipp_t *attrs
);</pre>
<p>This function validates and sets the driver data, including all defaults and ready (loaded) media.</p>
<dl> 
<dt>5</dt> 
<dd>Note: This function regenerates all of the driver-specific capability</dd> 
<dt>5</dt> 
<dd>attributes like &quot;media-col-database&quot;, &quot;sides-supported&quot;, and so forth.</dd> 
<dt>5</dt> 
<dd>Use the <i>papplPrinterSetDriverDefaults</i> or</dd> 
<dt>5</dt> 
<dd><i>papplPrinterSetReadyMedia</i> functions to efficiently change the</dd> 
<dt>5</dt> 
<dd>&quot;xxx-default&quot; or &quot;xxx-ready&quot; values, respectively.</dd>
</dl> <h3>papplPrinterSetDriverDefaults</h3>
<p>Set the default print option values.</p>

<pre>bool  papplPrinterSetDriverDefaults (
    pappl_printer_t *printer,
    pappl_pr_driver_data_t *data,
    int num_vendor,
    cups_option_t *vendor
);</pre>
<p>This function validates and sets the printer's default print options.</p>
<dl> 
<dt>5</dt> 
<dd>Note: Unlike <i>papplPrinterSetPrintDriverData</i>, this function only</dd> 
<dt>5</dt> 
<dd>changes the &quot;xxx_default&quot; members of the driver data and is considered</dd> 
<dt>5</dt> 
<dd>lightweight.</dd>
</dl> <h3>papplPrinterSetGeoLocation</h3>
<p>Set the geo-location value as a &quot;geo:&quot; URI.</p>

<pre>void papplPrinterSetGeoLocation (
    pappl_printer_t *printer,
    const char *value
);</pre>
<p>This function sets the printer's geographic location as a &quot;geo:&quot; URI. If <b>NULL</b>, the location is cleared to the 'unknown' value.</p> <h3>papplPrinterSetImpressionsCompleted</h3>
<p>Add impressions (sides) to the <br/> total count of printed impressions.</p>

<pre>void papplPrinterSetImpressionsCompleted (
    pappl_printer_t *printer,
    int add
);</pre>
<p>This function adds to the printer's impressions counter. An impression is one side of an output page.</p> <h3>papplPrinterSetLocation</h3>
<p>Set the location string.</p>

<pre>void papplPrinterSetLocation (
    pappl_printer_t *printer,
    const char *value
);</pre>
<p>This function sets the printer's human-readable location string. If <b>NULL</b>, the location is cleared.</p> <h3>papplPrinterSetMaxActiveJobs</h3>
<p>Set the maximum number of active jobs for <br/> the printer.</p>

<pre>void papplPrinterSetMaxActiveJobs (
    pappl_printer_t *printer,
    int max_active_jobs
);</pre>
<p>This function sets the maximum number of jobs that can be spooled on the printer at one time.</p>
<dl> 
<dt>5</dt> 
<dd>Note: This limit does not apply to streaming raster formats such as PWG</dd> 
<dt>5</dt> 
<dd>Raster since they are not spooled.</dd>
</dl> <h3>papplPrinterSetMaxCompletedJobs</h3>
<p>Set the maximum number of completed <br/> jobs for the printer.</p>

<pre>void papplPrinterSetMaxCompletedJobs (
    pappl_printer_t *printer,
    int max_completed_jobs
);</pre>
<p>This function sets the maximum number of aborted, canceled, or completed jobs that are retained in the job history.</p> <h3>papplPrinterSetMaxPreservedJobs</h3>
<p>Set the maximum number of preserved <br/> jobs for the printer.</p>

<pre>void papplPrinterSetMaxPreservedJobs (
    pappl_printer_t *printer,
    int max_preserved_jobs
);</pre>
<p>This function sets the maximum number of aborted, canceled, or completed jobs that are preserved (with document data) in the job history.</p> <h3>papplPrinterSetNextJobID</h3>
<p>Set the next &quot;job-id&quot; value.</p>

<pre>void papplPrinterSetNextJobID (
    pappl_printer_t *printer,
    int next_job_id
);</pre>
<p>This function sets the next unique positive integer identifier that will be used for a job.</p>
<dl> 
<dt>5</dt> 
<dd>Note: This function is normally only called once to restore the previous</dd> 
<dt>5</dt> 
<dd>state of the printer.</dd>
</dl> <h3>papplPrinterSetOrganization</h3>
<p>Set the organization name.</p>

<pre>void papplPrinterSetOrganization (
    pappl_printer_t *printer,
    const char *value
);</pre>
<p>This function sets the printer's organization name. If <b>NULL</b> the value is cleared.</p> <h3>papplPrinterSetOrganizationalUnit</h3>
<p>Set the organizational unit name.</p>

<pre>void papplPrinterSetOrganizationalUnit (
    pappl_printer_t *printer,
    const char *value
);</pre>
<p>This function sets the printer's organizational unit name. If <b>NULL</b> the value is cleared.</p> <h3>papplPrinterSetPrintGroup</h3>
<p>Set the print authorization group, if any.</p>

<pre>void papplPrinterSetPrintGroup (
    pappl_printer_t *printer,
    const char *value
);</pre>
<p>This function sets the printer's authorization group. If <b>NULL</b>, the group is cleared.</p>
<dl> 
<dt>5</dt> 
<dd>Note: The authorization group is only used if the system is created with a</dd> 
<dt>5</dt> 
<dd>named authorization service.</dd>
</dl> <h3>papplPrinterSetReadyMedia</h3>
<p>Set the ready (loaded) media.</p>

<pre>bool  papplPrinterSetReadyMedia (
    pappl_printer_t *printer,
    int num_ready,
    pappl_media_col_t *ready
);</pre>
<p>This function validates and sets the printer's ready (loaded) media.</p> <h3>papplPrinterSetReasons</h3>
<p>Add or remove values from <br/> &quot;printer-state-reasons&quot;.</p>

<pre>void papplPrinterSetReasons (
    pappl_printer_t *printer,
    pappl_preason_t add,
    pappl_preason_t remove
);</pre>
<p>This function updates the printer state reasons bitfield by clearing any bit values in the &quot;remove&quot; argument and setting any bit values in the &quot;add&quot; argument.</p> <h3>papplPrinterSetSupplies</h3>
<p>Set/update the supplies for a printer.</p>

<pre>void papplPrinterSetSupplies (
    pappl_printer_t *printer,
    int num_supplies,
    pappl_supply_t *supplies
);</pre>
<p>This function updates the supply information for the printer.</p> <h3>papplPrinterSetUSB</h3>
<p>Set the USB vendor and product IDs for a printer.</p>

<pre>void papplPrinterSetUSB (
    pappl_printer_t *printer,
    unsigned vendor_id,
    unsigned product_id,
    pappl_uoptions_t options,
    const char *storagefile,
    pappl_pr_usb_cb_t usb_cb,
    void *usb_cbdata
);</pre>
<p>This function sets the USB vendor and product IDs for a printer as well as specifying USB gadget options when the printer is registered with the USB device controller.</p>
<p>The <b>usb_cb</b> argument specifies a processing callback that is called for every byte of data sent from the USB host and which is responsible for interpreting the data, writing data to the device, and handling back-channel data.</p>
<dl> 
<dt>5</dt> 
<dd>Note: USB gadget functionality is currently only available when running</dd> 
<dt>5</dt> 
<dd>on Linux with compatible hardware such as the Raspberry Pi Zero and 4B.</dd>
</dl> <h2>STRUCTURES</h2> <h3>pappl_icon_s</h3>
<p>Printer PNG icon structure</p>

<pre>struct pappl_icon_s
{
  const void *data;
  size_t datalen;
  char filename[256];
};</pre> <h3>pappl_media_col_s</h3>
<p>Media details structure</p>

<pre>struct pappl_media_col_s
{
  int bottom_margin;
  int left_margin;
  int left_offset;
  int right_margin;
  int size_length;
  char size_name[64];
  int size_width;
  char source[64];
  int top_margin;
  int top_offset;
  pappl_media_tracking_t tracking;
  char type[64];
};</pre> <h3>pappl_pr_driver_data_s</h3>
<p>Printer driver data</p>

<pre>struct pappl_pr_driver_data_s
{
  const char *bin[PAPPL_MAX_BIN];
  int bin_default;
  bool borderless;
  int bottom_top;
  pappl_color_mode_t color_default;
  pappl_color_mode_t color_supported;
  pappl_content_t content_default;
  int darkness_configured;
  int darkness_default;
  int darkness_supported;
  pappl_pr_delete_cb_t delete_cb;
  pappl_duplex_t duplex;
  void *extension;
  const char *features[PAPPL_MAX_VENDOR];
  pappl_finishings_t finishings;
  pappl_raster_type_t force_raster_type;
  const char *format;
  pappl_dither_t gdither;
  bool has_supplies;
  pappl_icon_t icons[3];
  pappl_pr_identify_cb_t identify_cb;
  pappl_identify_actions_t identify_default;
  pappl_identify_actions_t identify_supported;
  bool input_face_up;
  pappl_kind_t kind;
  int left_offset_supported[2];
  int left_right;
  char make_and_model[128];
  const char *media[PAPPL_MAX_MEDIA];
  pappl_media_col_t media_default;
  pappl_media_col_t media_ready[PAPPL_MAX_SOURCE];
  pappl_label_mode_t mode_configured;
  pappl_label_mode_t mode_supported;
  int num_bin;
  int num_features;
  int num_media;
  int num_resolution;
  int num_source;
  int num_type;
  int num_vendor;
  ipp_orient_t orient_default;
  bool output_face_up;
  pappl_dither_t pdither;
  int ppm;
  int ppm_color;
  pappl_pr_printfile_cb_t printfile_cb;
  ipp_quality_t quality_default;
  pappl_raster_type_t raster_types;
  pappl_pr_rendjob_cb_t rendjob_cb;
  pappl_pr_rendpage_cb_t rendpage_cb;
  pappl_pr_rstartjob_cb_t rstartjob_cb;
  pappl_pr_rstartpage_cb_t rstartpage_cb;
  pappl_pr_rwriteline_cb_t rwriteline_cb;
  pappl_scaling_t scaling_default;
  pappl_sides_t sides_default;
  pappl_sides_t sides_supported;
  const char *source[PAPPL_MAX_SOURCE];
  int speed_default;
  int speed_supported[2];
  pappl_pr_status_cb_t status_cb;
  int tear_offset_configured;
  int tear_offset_supported[2];
  pappl_pr_testpage_cb_t testpage_cb;
  int top_offset_supported[2];
  pappl_media_tracking_t tracking_supported;
  const char *type[PAPPL_MAX_TYPE];
  const char *vendor[PAPPL_MAX_VENDOR];
  int x_default;
  int x_resolution[PAPPL_MAX_RESOLUTION];
  int y_default;
  int y_resolution[PAPPL_MAX_RESOLUTION];
};</pre> <h3>pappl_pr_options_s</h3>
<p>Combined print job options</p>

<pre>struct pappl_pr_options_s
{
  int copies;
  int darkness_configured;
  pappl_dither_t dither;
  pappl_finishings_t finishings;
  unsigned first_page;
  cups_page_header_t header;
  unsigned last_page;
  pappl_media_col_t media;
  unsigned num_pages;
  int num_vendor;
  ipp_orient_t orientation_requested;
  char output_bin[64];
  pappl_color_mode_t print_color_mode;
  pappl_content_t print_content_optimize;
  int print_darkness;
  ipp_quality_t print_quality;
  pappl_scaling_t print_scaling;
  int print_speed;
  int printer_resolution[2];
  pappl_sides_t sides;
  cups_option_t *vendor;
};</pre> <h2>TYPES</h2> <h3>pappl_color_mode_t</h3>
<p>Bitfield for IPP &quot;print-color-mode&quot; values</p>

<pre>typedef unsigned pappl_color_mode_t;</pre> <h3>pappl_content_t</h3>
<p>Bitfield for IPP &quot;print-content-optimize&quot; values</p>

<pre>typedef unsigned pappl_content_t;</pre> <h3>pappl_default_cb_t</h3>
<p>papplIterateDefaults callback</p>

<pre>typedef void (*pappl_default_cb_t)(ipp_attribute_t *attr, void *data);</pre> <h3>pappl_duplex_t</h3>
<p>Duplex printing support</p>

<pre>typedef enum pappl_duplex_e pappl_duplex_t;</pre> <h3>pappl_finishings_t</h3>
<p>Bitfield for IPP &quot;finishings&quot; values</p>

<pre>typedef unsigned pappl_finishings_t;</pre> <h3>pappl_icon_t</h3>
<p>Printer PNG icon structure</p>

<pre>typedef struct pappl_icon_s pappl_icon_t;</pre> <h3>pappl_identify_actions_t</h3>
<p>Bitfield for IPP &quot;identify-actions&quot; values</p>

<pre>typedef unsigned pappl_identify_actions_t;</pre> <h3>pappl_job_cb_t</h3>
<p>papplIterateXxxJobs callback function</p>

<pre>typedef void (*pappl_job_cb_t)(pappl_job_t *job, void *data);</pre> <h3>pappl_kind_t</h3>
<p>Bitfield for IPP &quot;printer-kind&quot; values</p>

<pre>typedef unsigned pappl_kind_t;</pre> <h3>pappl_label_mode_t</h3>
<p>Bitfield for IPP &quot;label-mode-xxx&quot; values</p>

<pre>typedef unsigned short pappl_label_mode_t;</pre> <h3>pappl_media_col_t</h3>
<p>Media details structure</p>

<pre>typedef struct pappl_media_col_s pappl_media_col_t;</pre> <h3>pappl_media_tracking_t</h3>
<p>Bitfield for IPP &quot;media-tracking&quot; values</p>

<pre>typedef unsigned short pappl_media_tracking_t;</pre> <h3>pappl_pr_delete_cb_t</h3>
<p>Printer deletion callback</p>

<pre>typedef void (*pappl_pr_delete_cb_t)(pappl_printer_t *printer, pappl_pr_driver_data_t *data);</pre> <h3>pappl_pr_identify_cb_t</h3>
<p>Identify-Printer callback</p>

<pre>typedef void (*pappl_pr_identify_cb_t)(pappl_printer_t *printer, pappl_identify_actions_t actions, const char *message);</pre> <h3>pappl_pr_printfile_cb_t</h3>
<p>Print a &quot;raw&quot; job callback</p>

<pre>typedef bool (*pappl_pr_printfile_cb_t)(pappl_job_t *job, pappl_pr_options_t *options, pappl_device_t *device);</pre> <h3>pappl_pr_rendjob_cb_t</h3>
<p>End a raster job callback</p>

<pre>typedef bool (*pappl_pr_rendjob_cb_t)(pappl_job_t *job, pappl_pr_options_t *options, pappl_device_t *device);</pre> <h3>pappl_pr_rendpage_cb_t</h3>
<p>End a raster page callback</p>

<pre>typedef bool (*pappl_pr_rendpage_cb_t)(pappl_job_t *job, pappl_pr_options_t *options, pappl_device_t *device, unsigned page);</pre> <h3>pappl_pr_rstartjob_cb_t</h3>
<p>Start a raster job callback</p>

<pre>typedef bool (*pappl_pr_rstartjob_cb_t)(pappl_job_t *job, pappl_pr_options_t *options, pappl_device_t *device);</pre> <h3>pappl_pr_rstartpage_cb_t</h3>
<p>Start a raster page callback</p>

<pre>typedef bool (*pappl_pr_rstartpage_cb_t)(pappl_job_t *job, pappl_pr_options_t *options, pappl_device_t *device, unsigned page);</pre> <h3>pappl_pr_rwriteline_cb_t</h3>
<p>Write a line of raster graphics callback</p>

<pre>typedef bool (*pappl_pr_rwriteline_cb_t)(pappl_job_t *job, pappl_pr_options_t *options, pappl_device_t *device, unsigned y, const unsigned char *line);</pre> <h3>pappl_pr_status_cb_t</h3>
<p>Update printer status callback</p>

<pre>typedef bool (*pappl_pr_status_cb_t)(pappl_printer_t *printer);</pre> <h3>pappl_pr_testpage_cb_t</h3>
<p>Print a test page callback</p>

<pre>typedef const char * (*pappl_pr_testpage_cb_t)(pappl_printer_t *printer, char *buffer, size_t bufsize);</pre> <h3>pappl_pr_usb_cb_t</h3>
<p>Raw USB IO callback</p>

<pre>typedef ssize_t (*pappl_pr_usb_cb_t)(pappl_printer_t *printer, pappl_device_t *device, void *buffer, size_t bufsize, size_t bytes, void *data);</pre> <h3>pappl_raster_type_t</h3>
<p>Bitfield for IPP &quot;pwg-raster-document-type-supported&quot; values</p>

<pre>typedef unsigned pappl_raster_type_t;</pre> <h3>pappl_scaling_t</h3>
<p>Bitfield for IPP &quot;print-scaling&quot; values</p>

<pre>typedef unsigned pappl_scaling_t;</pre> <h3>pappl_sides_t</h3>
<p>Bitfield for IPP &quot;sides&quot; values</p>

<pre>typedef unsigned pappl_sides_t;</pre> <h3>pappl_uoptions_t</h3>
<p>USB gadget options bitfield</p>

<pre>typedef unsigned pappl_uoptions_t;</pre> <h2>SEE ALSO</h2>
<p><b>pappl</b>(1), <b>pappl-client</b>(3), <b>pappl-device</b>(3), <b>pappl-job</b>(3), <b>pappl-log</b>(3), <b>pappl-mainline</b>(3), <b>pappl-makeresheader</b>(1), <b>pappl-printer</b>(3), <b>pappl-resource</b>(3), <b>pappl-system</b>(3), https://www.msweet.org/pappl</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2019-2022 by Michael R Sweet.</p>
<p><b>PAPPL</b> is licensed under the Apache License Version 2.0 with an (optional) exception to allow linking against GPL2/LGPL2 software (like older versions of CUPS), so it can be used <i>freely</i> in any project you'd like. See the files &quot;LICENSE&quot; and &quot;NOTICE&quot; in the source distribution for more information.</p>
