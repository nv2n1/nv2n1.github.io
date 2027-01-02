---
title: "pappl-system(3)"
name: "pappl-system"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pappl-system/"
description: "pappl-system – pappl system functions"
---

<p>pappl-system – pappl system functions</p> <h2>LIBRARY</h2>
<p>Printer Application Framework (libpappl, &quot;pkg-config --cflags --libs pappl&quot;)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;pappl/pappl.h&gt;
typedef struct _pappl_system_s pappl_system_t;
bool
papplSystemAddListeners(pappl_system_t *system, const char *name);
void
papplSystemAddMIMEFilter(pappl_system_t *system, const char *srctype, const char *dsttype, pappl_mime_filter_cb_t cb, void *data);
void
papplSystemCleanJobs(pappl_system_t *system);
pappl_system_t *
papplSystemCreate(pappl_soptions_t options, const char *name, int port, const char *subtypes, const char *spooldir, const char *logfile, pappl_loglevel_t loglevel, const char *auth_service, bool tls_only);
void
papplSystemDelete(pappl_system_t *system);
pappl_printer_t *
papplSystemFindPrinter(pappl_system_t *system, const char *resource, int printer_id, const char *device_uri);
char *
papplSystemGetAdminGroup(pappl_system_t *system, char *buffer, size_t bufsize);
const char *
papplSystemGetAuthService(pappl_system_t *system);
pappl_contact_t *
papplSystemGetContact(pappl_system_t *system, pappl_contact_t *contact);
int
papplSystemGetDefaultPrinterID(pappl_system_t *system);
char *
papplSystemGetDefaultPrintGroup(pappl_system_t *system, char *buffer, size_t bufsize);
char *
papplSystemGetDNSSDName(pappl_system_t *system, char *buffer, size_t bufsize);
const char *
papplSystemGetFooterHTML(pappl_system_t *system);
char *
papplSystemGetGeoLocation(pappl_system_t *system, char *buffer, size_t bufsize);
char *
papplSystemGetHostname(pappl_system_t *system, char *buffer, size_t bufsize);
char *
papplSystemGetLocation(pappl_system_t *system, char *buffer, size_t bufsize);
pappl_loglevel_t
papplSystemGetLogLevel(pappl_system_t *system);
size_t
papplSystemGetMaxLogSize(pappl_system_t *system);
char *
papplSystemGetName(pappl_system_t *system, char *buffer, size_t bufsize);
int
papplSystemGetNextPrinterID(pappl_system_t *system);
pappl_soptions_t
papplSystemGetOptions(pappl_system_t *system);
char *
papplSystemGetOrganization(pappl_system_t *system, char *buffer, size_t bufsize);
char *
papplSystemGetOrganizationalUnit(pappl_system_t *system, char *buffer, size_t bufsize);
char *
papplSystemGetPassword(pappl_system_t *system, char *buffer, size_t bufsize);
int
papplSystemGetPort(pappl_system_t *system);
const char *
papplSystemGetServerHeader(pappl_system_t *system);
char *
papplSystemGetSessionKey(pappl_system_t *system, char *buffer, size_t bufsize);
bool
papplSystemGetTLSOnly(pappl_system_t *system);
const char *
papplSystemGetUUID(pappl_system_t *system);
int
papplSystemGetVersions(pappl_system_t *system, int max_versions, pappl_version_t *versions);
char *
papplSystemHashPassword(pappl_system_t *system, const char *salt, const char *password, char *buffer, size_t bufsize);
bool
papplSystemIsRunning(pappl_system_t *system);
bool
papplSystemIsShutdown(pappl_system_t *system);
void
papplSystemIteratePrinters(pappl_system_t *system, pappl_printer_cb_t cb, void *data);
bool
papplSystemLoadState(pappl_system_t *system, const char *filename);
const char *
papplSystemMatchDriver(pappl_system_t *system, const char *device_id);
void
papplSystemRemoveResource(pappl_system_t *system, const char *path);
void
papplSystemRun(pappl_system_t *system);
bool
papplSystemSaveState(pappl_system_t *system, const char *filename);
void
papplSystemSetAdminGroup(pappl_system_t *system, const char *value);
void
papplSystemSetContact(pappl_system_t *system, pappl_contact_t *contact);
void
papplSystemSetDefaultPrinterID(pappl_system_t *system, int default_printer_id);
void
papplSystemSetDefaultPrintGroup(pappl_system_t *system, const char *value);
void
papplSystemSetDrivers(pappl_system_t *system, int num_drivers, pappl_driver_t *drivers, pappl_driver_cb_t cb, void *data);
void
papplSystemSetDNSSDName(pappl_system_t *system, const char *value);
void
papplSystemSetFooterHTML(pappl_system_t *system, const char *html);
void
papplSystemSetGeoLocation(pappl_system_t *system, const char *value);
void
papplSystemSetHostname(pappl_system_t *system, const char *value);
void
papplSystemSetLocation(pappl_system_t *system, const char *value);
void
papplSystemSetLogLevel(pappl_system_t *system, pappl_loglevel_t loglevel);
void
papplSystemSetMaxLogSize(pappl_system_t *system, size_t maxSize);
void
papplSystemSetMIMECallback(pappl_system_t *system, pappl_mime_cb_t cb, void *data);
void
papplSystemSetNextPrinterID(pappl_system_t *system, int next_printer_id);
void
papplSystemSetOperationCallback(pappl_system_t *system, pappl_ipp_op_cb_t cb, void *data);
void
papplSystemSetOrganization(pappl_system_t *system, const char *value);
void
papplSystemSetOrganizationalUnit(pappl_system_t *system, const char *value);
void
papplSystemSetPassword(pappl_system_t *system, const char *hash);
void
papplSystemSetSaveCallback(pappl_system_t *system, pappl_save_cb_t cb, void *data);
void
papplSystemSetUUID(pappl_system_t *system, const char *value);
void
papplSystemSetVersions(pappl_system_t *system, int num_versions, pappl_version_t *versions);
void
papplSystemShutdown(pappl_system_t *system);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>PAPPL</b> system functions provide access to the system object. System are created and deleted by the printer application while the life cycle of the <b>pappl_system_t</b> object is managed automatically for the printer application. The <b>papplSystemCreate</b> function creates a new system while the <b>papplSystemDelete</b> function deletes a system.</p>
<p>The <b>papplSystemRun</b> function starts a system while the <b>papplSystemShutdown</b> function stops a running system.</p>
<p>The <b>papplSystemGet</b> functions get the current values associated with a system while the <b>papplSystemSet</b> functions set the current values associated with a system.</p> <h2>ENUMERATIONS</h2> <h3>pappl_netconf_e</h3>
<p>Network configuration mode</p>
<dl> 
<dt>PAPPL_NETCONF_DHCP</dt> 
<dd>Full DHCP</dd> 
<dt>PAPPL_NETCONF_DHCP_MANUAL</dt> 
<dd>DHCP with manual IP address</dd> 
<dt>PAPPL_NETCONF_MANUAL</dt> 
<dd>Manual IP, netmask, and router</dd> 
<dt>PAPPL_NETCONF_OFF</dt> 
<dd>Turn network interface off</dd>
</dl> <h3>pappl_soptions_e</h3>
<p>System option bits</p>
<dl> 
<dt>PAPPL_SOPTIONS_DNSSD_HOST</dt> 
<dd>Use hostname in DNS-SD service names instead of serial number/UUID</dd> 
<dt>PAPPL_SOPTIONS_MULTI_QUEUE</dt> 
<dd>Support multiple printers</dd> 
<dt>PAPPL_SOPTIONS_NONE</dt> 
<dd>No options</dd> 
<dt>PAPPL_SOPTIONS_NO_TLS</dt> 
<dd>Disable TLS support</dd> 
<dt>PAPPL_SOPTIONS_RAW_SOCKET</dt> 
<dd>Accept jobs via raw sockets</dd> 
<dt>PAPPL_SOPTIONS_USB_PRINTER</dt> 
<dd>Accept jobs via USB for default printer (embedded Linux only)</dd> 
<dt>PAPPL_SOPTIONS_WEB_INTERFACE</dt> 
<dd>Enable the standard web pages</dd> 
<dt>PAPPL_SOPTIONS_WEB_LOG</dt> 
<dd>Enable the log file page</dd> 
<dt>PAPPL_SOPTIONS_WEB_NETWORK</dt> 
<dd>Enable the network settings page</dd> 
<dt>PAPPL_SOPTIONS_WEB_REMOTE</dt> 
<dd>Allow remote queue management (vs. localhost only)</dd> 
<dt>PAPPL_SOPTIONS_WEB_SECURITY</dt> 
<dd>Enable the user/password settings page</dd> 
<dt>PAPPL_SOPTIONS_WEB_TLS</dt> 
<dd>Enable the TLS settings page</dd>
</dl> <h3>pappl_wifi_state_e</h3>
<p>&quot;printer-wifi-state&quot; values</p>
<dl> 
<dt>PAPPL_WIFI_STATE_CANNOT_JOIN</dt> 
<dd>´cannot-join'</dd> 
<dt>PAPPL_WIFI_STATE_JOINING</dt> 
<dd>´joining'</dd> 
<dt>PAPPL_WIFI_STATE_NOT_CONFIGURED</dt> 
<dd>´not-configured'</dd> 
<dt>PAPPL_WIFI_STATE_NOT_VISIBLE</dt> 
<dd>´not-visible'</dd> 
<dt>PAPPL_WIFI_STATE_OFF</dt> 
<dd>´off'</dd> 
<dt>PAPPL_WIFI_STATE_ON</dt> 
<dd>´on'</dd>
</dl> <h2>FUNCTIONS</h2> <h3>papplSystemAddEvent</h3>
<p>Add a notification event.</p>

<pre>void papplSystemAddEvent (
    pappl_system_t *system,
    pappl_printer_t *printer,
    pappl_job_t *job,
    pappl_event_t event,
    const char *message,
    ...
);</pre> <h3>papplSystemAddListeners</h3>
<p>Add network or domain socket listeners.</p>

<pre>bool  papplSystemAddListeners (
    pappl_system_t *system,
    const char *name
);</pre>
<p>This function adds socket listeners. The &quot;name&quot; parameter specifies the listener address. Names starting with a slash (/) specify a UNIX domain socket path, otherwise the name is treated as a fully-qualified domain name or numeric IPv4 or IPv6 address. If name is <b>NULL</b>, the &quot;any&quot; addresses are used (&quot;0.0.0.0&quot; and &quot;[::]&quot;).</p>
<p>Listeners cannot be added after <i>papplSystemRun</i> is called.</p> <h3>papplSystemAddMIMEFilter</h3>
<p>Add a file filter to the system.</p>

<pre>void papplSystemAddMIMEFilter (
    pappl_system_t *system,
    const char *srctype,
    const char *dsttype,
    pappl_mime_filter_cb_t cb,
    void *data
);</pre>
<p>This function adds a file filter to the system to be used for processing different kinds of document data in print jobs. The &quot;srctype&quot; and &quot;dsttype&quot; arguments specify the source and destination MIME media types as constant strings. A destination MIME media type of &quot;image/pwg-raster&quot; specifies a filter that uses the driver's raster interface. Other destination types imply direct submission to the output device using the <b>papplDeviceXxx</b> functions.</p>
<dl> 
<dt>5</dt> 
<dd>Note: This function may not be called while the system is running.</dd>
</dl> <h3>papplSystemAddTimerCallback</h3>
<p>Add a timer callback to a system.</p>

<pre>bool  papplSystemAddTimerCallback (
    pappl_system_t *system,
    time_t start,
    int interval,
    pappl_timer_cb_t cb,
    void *cb_data
);</pre>
<p>This function schedules a function that will be called on the main run loop thread at the specified time and optionally every &quot;interval&quot; seconds thereafter. The timing accuracy is typically within a few milliseconds but is not guaranteed. Since the callback is run on the main run loop thread, functions should create a new thread for any long-running operations.</p>
<p>The callback function receives the &quot;system&quot; and &quot;cb_data&quot; pointers and returns <b>true</b> to repeat the timer or <b>false</b> to remove it:</p>

<pre>    bool my_timer_cb(pappl_system_t *system, void *cb_data)
    {
      ... do periodic task ...
      return (true); // repeat the timer
    }
</pre>
 <h3>papplSystemCreate</h3>
<p>Create a system object.</p>

<pre>pappl_system_t * papplSystemCreate (
    pappl_soptions_t options,
    const char *name,
    int port,
    const char *subtypes,
    const char *spooldir,
    const char *logfile,
    pappl_loglevel_t loglevel,
    const char *auth_service,
    bool tls_only
);</pre>
<p>This function creates a new system object, which is responsible for managing all the printers, jobs, and resources used by the printer application.</p>
<p>The &quot;options&quot; argument specifies which options are enabled for the server:</p>
<ul> <li><b>PAPPL_SOPTIONS_NONE</b>: No options.</li> <li><b>PAPPL_SOPTIONS_DNSSD_HOST</b>: When resolving DNS-SD service name collisions, <br/> use the DNS-SD hostname instead of a serial number or UUID.</li> <li><b>PAPPL_SOPTIONS_WEB_LOG</b>: Include the log file web page.</li> <li><b>PAPPL_SOPTIONS_MULTI_QUEUE</b>: Support multiple printers.</li> <li><b>PAPPL_SOPTIONS_WEB_NETWORK</b>: Include the network settings web page.</li> <li><b>PAPPL_SOPTIONS_RAW_SOCKET</b>: Accept jobs via raw sockets starting on port <br/> 9100 (all but Windows).</li> <li><b>PAPPL_SOPTIONS_WEB_REMOTE</b>: Allow remote queue management.</li> <li><b>PAPPL_SOPTIONS_WEB_SECURITY</b>: Include the security settings web page.</li> <li><b>PAPPL_SOPTIONS_WEB_INTERFACE</b>: Include the standard printer and job monitoring <br/> web pages.</li> <li><b>PAPPL_SOPTIONS_WEB_TLS</b>: Include the TLS settings page.</li> <li><b>PAPPL_SOPTIONS_USB_PRINTER</b>: Accept jobs via USB for the default printer <br/> (embedded Linux only).</li>
</ul>
<p>The &quot;name&quot; argument specifies a human-readable name for the system.</p>
<p>The &quot;port&quot; argument specifies the port number to bind to. A value of <b>0</b> will cause an available port number to be assigned when the first listener is added with the <i>papplSystemAddListeners</i> function.</p>
<p>The &quot;subtypes&quot; argument specifies one or more comma-delimited DNS-SD service sub-types such as &quot;_print&quot; and &quot;_universal&quot;.</p>
<p>The &quot;spooldir&quot; argument specifies the location of job files. If <b>NULL</b>, a temporary directory is created.</p>
<p>The &quot;logfile&quot; argument specifies where to send log messages. If <b>NULL</b>, the log messages are written to a temporary file.</p>
<p>The &quot;loglevel&quot; argument specifies the initial logging level.</p>
<p>The &quot;auth_service&quot; argument specifies a PAM authentication service name. If <b>NULL</b>, no user authentication will be provided.</p>
<p>The &quot;tls_only&quot; argument controls whether the printer application will accept unencrypted connections. In general, this argument should always be <b>false</b> (allow unencrypted connections) since not all clients support encrypted printing.</p> <h3>papplSystemCreatePrinters</h3>
<p>Create newly discovered printers.</p>

<pre>bool  papplSystemCreatePrinters (
    pappl_system_t *system,
    pappl_devtype_t types,
    pappl_pr_create_cb_t cb,
    void *cb_data
);</pre>
<p>This function lists all devices specified by &quot;types&quot; and attempts to add any new printers that are found. The callback function &quot;cb&quot; is invoked for each printer that is added.</p> <h3>papplSystemDelete</h3>
<p>Delete a system object.</p>

<pre>void papplSystemDelete (
    pappl_system_t *system
);</pre>
<dl> 
<dt>5</dt> 
<dd>Note: A system object cannot be deleted while the system is running.</dd>
</dl> <h3>papplSystemFindLoc</h3>
<p>Find a localization for the given printer and language.</p>

<pre>pappl_loc_t * papplSystemFindLoc (
    pappl_system_t *system,
    const char *language
);</pre> <h3>papplSystemFindPrinter</h3>
<p>Find a printer by resource, ID, or device URI.</p>

<pre>pappl_printer_t * papplSystemFindPrinter (
    pappl_system_t *system,
    const char *resource,
    int printer_id,
    const char *device_uri
);</pre>
<p>This function finds a printer contained in the system using its resource path, unique integer identifier, or device URI. If none of these is specified, the current default printer is returned.</p> <h3>papplSystemFindSubscription</h3>
<p>Find a subscription.</p>

<pre>pappl_subscription_t * papplSystemFindSubscription (
    pappl_system_t *system,
    int sub_id
);</pre>
<p>This function finds the numbered event notification subscription on a system.</p> <h3>papplSystemGetAdminGroup</h3>
<p>Get the current administrative group, if any.</p>

<pre>char * papplSystemGetAdminGroup (
    pappl_system_t *system,
    char *buffer,
    size_t bufsize
);</pre>
<p>This function copies the current administrative group, if any, to the specified buffer.</p> <h3>papplSystemGetAuthService</h3>
<p>Get the PAM authorization service, if any.</p>

<pre>const char * papplSystemGetAuthService (
    pappl_system_t *system
);</pre>
<p>This function returns the PAM authorization service being used by the system for authentication, if any.</p> <h3>papplSystemGetContact</h3>
<p>Get the &quot;system-contact&quot; value.</p>

<pre>pappl_contact_t * papplSystemGetContact (
    pappl_system_t *system,
    pappl_contact_t *contact
);</pre>
<p>This function copies the current system contact information to the specified buffer.</p> <h3>papplSystemGetDNSSDName</h3>
<p>Get the current DNS-SD service name.</p>

<pre>char * papplSystemGetDNSSDName (
    pappl_system_t *system,
    char *buffer,
    size_t bufsize
);</pre>
<p>This function copies the current DNS-SD service name of the system, if any, to the specified buffer.</p> <h3>papplSystemGetDefaultPrintGroup</h3>
<p>Get the default print group, if any.</p>

<pre>char * papplSystemGetDefaultPrintGroup (
    pappl_system_t *system,
    char *buffer,
    size_t bufsize
);</pre>
<p>This function copies the current default print group, if any, to the specified buffer.</p> <h3>papplSystemGetDefaultPrinterID</h3>
<p>Get the current &quot;default-printer-id&quot; value.</p>

<pre>int  papplSystemGetDefaultPrinterID (
    pappl_system_t *system
);</pre>
<p>This function returns the positive integer identifier for the current default printer or <b>0</b> if there is no default printer.</p> <h3>papplSystemGetFooterHTML</h3>
<p>Get the footer HTML for the web interface, if any.</p>

<pre>const char * papplSystemGetFooterHTML (
    pappl_system_t *system
);</pre>
<p>This function returns the HTML for the web page footer, if any. The footer HTML can be set using the <i>papplSystemSetFooterHTML</i> function.</p> <h3>papplSystemGetGeoLocation</h3>
<p>Get the system geo-location string, if any.</p>

<pre>char * papplSystemGetGeoLocation (
    pappl_system_t *system,
    char *buffer,
    size_t bufsize
);</pre>
<p>This function copies the current system geographic location as a &quot;geo:&quot; URI to the specified buffer.</p> <h3>papplSystemGetHostName</h3>
<p>Get the system hostname.</p>

<pre>char * papplSystemGetHostName (
    pappl_system_t *system,
    char *buffer,
    size_t bufsize
);</pre>
<p>This function copies the current system hostname to the specified buffer.</p> <h3>papplSystemGetHostPort</h3>
<p>Get the port number for network connections to <br/> the system.</p>

<pre>int  papplSystemGetHostPort (
    pappl_system_t *system
);</pre>
<p>This function returns the port number that is used for network connections to the system.</p> <h3>papplSystemGetLocation</h3>
<p>Get the system location string, if any.</p>

<pre>char * papplSystemGetLocation (
    pappl_system_t *system,
    char *buffer,
    size_t bufsize
);</pre>
<p>This function copies the current human-readable location, if any, to the specified buffer.</p> <h3>papplSystemGetLogLevel</h3>
<p>Get the system log level.</p>

<pre>pappl_loglevel_t  papplSystemGetLogLevel (
    pappl_system_t *system
);</pre>
<p>This function returns the current system log level as an enumeration.</p> <h3>papplSystemGetMaxClients</h3>
<p>Get the maximum number of clients.</p>

<pre>int  papplSystemGetMaxClients (
    pappl_system_t *system
);</pre>
<p>This function gets the maximum number of simultaneous clients that are allowed by the system.</p> <h3>papplSystemGetMaxImageSize</h3>
<p>Get the maximum supported size for images.</p>

<pre>size_t  papplSystemGetMaxImageSize (
    pappl_system_t *system,
    int *max_width,
    int *max_height
);</pre>
<p>This function retrieves the image size limits in bytes (uncompressed), columns, and lines.</p> <h3>papplSystemGetMaxLogSize</h3>
<p>Get the maximum log file size.</p>

<pre>size_t  papplSystemGetMaxLogSize (
    pappl_system_t *system
);</pre>
<p>This function gets the maximum log file size, which is only used when logging directly to a file. When the limit is reached, the current log file is renamed to &quot;filename.O&quot; and a new log file is created. Set the maximum size to <b>0</b> to disable log file rotation.</p>
<p>The default maximum log file size is 1MiB or <b>1048576</b> bytes.</p> <h3>papplSystemGetMaxSubscriptions</h3>
<p>Get the maximum number of event subscriptions.</p>

<pre>size_t  papplSystemGetMaxSubscriptions (
    pappl_system_t *system
);</pre>
<p>This function gets the maximum number of event subscriptions that are allowed. A maximum of <b>0</b> means there is no limit.</p>
<p>The default maximum number of event subscriptions is 100.</p> <h3>papplSystemGetName</h3>
<p>Get the system name.</p>

<pre>char * papplSystemGetName (
    pappl_system_t *system,
    char *buffer,
    size_t bufsize
);</pre>
<p>This function copies the current system name to the specified buffer.</p> <h3>papplSystemGetNextPrinterID</h3>
<p>Get the next &quot;printer-id&quot; value.</p>

<pre>int  papplSystemGetNextPrinterID (
    pappl_system_t *system
);</pre>
<p>This function returns the positive integer identifier that will be used for the next printer that is created.</p> <h3>papplSystemGetOptions</h3>
<p>Get the system options.</p>

<pre>pappl_soptions_t  papplSystemGetOptions (
    pappl_system_t *system
);</pre>
<p>This function returns the system options as a bitfield.</p> <h3>papplSystemGetOrganization</h3>
<p>Get the system organization string, if any.</p>

<pre>char * papplSystemGetOrganization (
    pappl_system_t *system,
    char *buffer,
    size_t bufsize
);</pre>
<p>This function copies the current organization name, if any, to the specified buffer.</p> <h3>papplSystemGetOrganizationalUnit</h3>
<p>Get the system organizational unit string, if any.</p>

<pre>char * papplSystemGetOrganizationalUnit (
    pappl_system_t *system,
    char *buffer,
    size_t bufsize
);</pre>
<p>This function copies the current organizational unit name, if any, to the specified buffer.</p> <h3>papplSystemGetPassword</h3>
<p>Get the current web site access password.</p>

<pre>char * papplSystemGetPassword (
    pappl_system_t *system,
    char *buffer,
    size_t bufsize
);</pre>
<p>This function copies the current web site password hash, if any, to the specified buffer.</p>
<p>Note: The access password is only used when the PAM authentication service is not set.</p> <h3>papplSystemGetServerHeader</h3>
<p>Get the Server: header for HTTP responses.</p>

<pre>const char * papplSystemGetServerHeader (
    pappl_system_t *system
);</pre>
<p>This function returns the value of the HTTP &quot;Server:&quot; header that is used by the system.</p> <h3>papplSystemGetSessionKey</h3>
<p>Get the current session key.</p>

<pre>char * papplSystemGetSessionKey (
    pappl_system_t *system,
    char *buffer,
    size_t bufsize
);</pre>
<p>This function copies the current session key to the specified buffer. The session key is used for web interface forms to provide CSRF protection and is refreshed periodically.</p> <h3>papplSystemGetTLSOnly</h3>
<p>Get the TLS-only state of the system.</p>

<pre>bool  papplSystemGetTLSOnly (
    pappl_system_t *system
);</pre>
<p>This function returns whether the system will only accept encrypted connections.</p> <h3>papplSystemGetUUID</h3>
<p>Get the &quot;system-uuid&quot; value.</p>

<pre>const char * papplSystemGetUUID (
    pappl_system_t *system
);</pre>
<p>This function returns the system's UUID value.</p> <h3>papplSystemGetVersions</h3>
<p>Get the firmware names and versions.</p>

<pre>int  papplSystemGetVersions (
    pappl_system_t *system,
    int max_versions,
    pappl_version_t *versions
);</pre>
<p>This function copies the system firmware information to the specified buffer. The return value is always the number of firmware versions that have been set using the <i>papplSystemSetVersions</i> function, regardless of the value of the &quot;max_versions&quot; argument.</p> <h3>papplSystemHashPassword</h3>
<p>Generate a password hash using salt and password strings.</p>

<pre>char * papplSystemHashPassword (
    pappl_system_t *system,
    const char *salt,
    const char *password,
    char *buffer,
    size_t bufsize
);</pre>
<p>This function generates a password hash using the &quot;salt&quot; and &quot;password&quot; strings. The &quot;salt&quot; string should be <b>NULL</b> to generate a new password hash or the value of an existing password hash to verify that a given plaintext &quot;password&quot; string matches the password hash.</p>
<dl> 
<dt>5</dt> 
<dd>Note: Hashed access passwords are only used when the PAM authentication</dd> 
<dt>5</dt> 
<dd>service is not set.</dd>
</dl> <h3>papplSystemIsRunning</h3>
<p>Return whether the system is running.</p>

<pre>bool  papplSystemIsRunning (
    pappl_system_t *system
);</pre>
<p>This function returns whether the system is running.</p> <h3>papplSystemIsShutdown</h3>
<p>Return whether the system has been shutdown.</p>

<pre>bool  papplSystemIsShutdown (
    pappl_system_t *system
);</pre>
<p>This function returns whether the system is shutdown or scheduled to shutdown.</p> <h3>papplSystemIteratePrinters</h3>
<p>Iterate all of the printers.</p>

<pre>void papplSystemIteratePrinters (
    pappl_system_t *system,
    pappl_printer_cb_t cb,
    void *data
);</pre>
<p>This function iterates each of the printers managed by the system. The &quot;cb&quot; function is called once per printer with the &quot;system&quot; and &quot;data&quot; values.</p> <h3>papplSystemLoadState</h3>
<p>Load the previous system state.</p>

<pre>bool  papplSystemLoadState (
    pappl_system_t *system,
    const char *filename
);</pre>
<p>This function loads the previous system state from a file created by the <i>papplSystemSaveState</i> function. The system state contains all of the system object values, the list of printers, and the jobs for each printer.</p>
<p>When loading a printer definition, if the printer cannot be created (e.g., because the driver name is no longer valid) then that printer and all of its job history will be lost. In the case of a bad driver name, a printer application's driver callback can perform any necessary mapping of the driver name, including the use its auto-add callback to find a compatible new driver.</p>
<dl> 
<dt>5</dt> 
<dd>Note: This function must be called prior to <i>papplSystemRun</i>.</dd>
</dl> <h3>papplSystemMatchDriver</h3>
<pre>const char * papplSystemMatchDriver (
    pappl_system_t *system,
    const char *device_id
);</pre> <h3>papplSystemRemoveTimerCallback</h3>
<p>Remove a timer callback.</p>

<pre>void papplSystemRemoveTimerCallback (
    pappl_system_t *system,
    pappl_timer_cb_t cb,
    void *cb_data
);</pre>
<p>This function removes all matching timer callbacks from the specified system. Both the callback function and data must match to remove a timer.</p> <h3>papplSystemRun</h3>
<p>Run the printer application.</p>

<pre>void papplSystemRun (
    pappl_system_t *system
);</pre>
<p>This function runs the printer application, accepting new connections, handling requests, and processing jobs as needed. It returns once the system is shutdown, either through an IPP request or <b>SIGTERM</b>.</p> <h3>papplSystemSaveState</h3>
<p>Save the current system state.</p>

<pre>bool  papplSystemSaveState (
    pappl_system_t *system,
    const char *filename
);</pre>
<p>This function saves the current system state to a file. It is typically used with the <i>papplSystemSetSaveCallback</i> function to periodically save the state:</p>

<pre>    papplSystemSetSaveCallback(system, (pappl_save_cb_t)papplSystemSaveState,
        (void *)filename);
</pre>
 <h3>papplSystemSetAdminGroup</h3>
<p>Set the administrative group.</p>

<pre>void papplSystemSetAdminGroup (
    pappl_system_t *system,
    const char *value
);</pre>
<p>This function sets the group name used for administrative requests such as adding or deleting a printer.</p>
<dl> 
<dt>5</dt> 
<dd>Note: The administrative group is only used when the PAM authorization</dd> 
<dt>5</dt> 
<dd>service is also set when the system is created.</dd>
</dl> <h3>papplSystemSetAuthCallback</h3>
<p>Set an authentication callback for the specified scheme.</p>

<pre>void papplSystemSetAuthCallback (
    pappl_system_t *system,
    const char *auth_scheme,
    pappl_auth_cb_t auth_cb,
    void *auth_cbdata
);</pre>
<p>This function sets the authentication callback that is used for Client requests. The authentication callback is used for every Client request containing the WWW-Authenticate header (<b>HTTP_FIELD_WWW_AUTHENTICATE</b>). The callback returns one of the following status codes:</p>
<ul> <li><b>HTTP_STATUS_CONTINUE</b> if the authentication succeeded,</li> <li><b>HTTP_STATUS_UNAUTHORIZED</b> if the authentication failed, or</li> <li><b>HTTP_STATUS_FORBIDDEN</b> if the authentication succeeded but the user is <br/> not part of the specified group.</li>
</ul>
<dl> 
<dt>5</dt> 
<dd>Note: The authentication callback can only be set prior to calling</dd> 
<dt>5</dt> 
<dd><i>papplSystemRun</i>.</dd>
</dl> <h3>papplSystemSetContact</h3>
<p>Set the &quot;system-contact&quot; value.</p>

<pre>void papplSystemSetContact (
    pappl_system_t *system,
    pappl_contact_t *contact
);</pre>
<p>This function sets the system contact value.</p> <h3>papplSystemSetDNSSDName</h3>
<p>Set the DNS-SD service name.</p>

<pre>void papplSystemSetDNSSDName (
    pappl_system_t *system,
    const char *value
);</pre>
<p>This function sets the DNS-SD service name of the system. If <b>NULL</b>, the DNS-SD registration is removed.</p> <h3>papplSystemSetDefaultPrintGroup</h3>
<p>Set the default print group.</p>

<pre>void papplSystemSetDefaultPrintGroup (
    pappl_system_t *system,
    const char *value
);</pre>
<p>This function sets the default group name used for print requests.</p>
<dl> 
<dt>5</dt> 
<dd>Note: The default print group is only used when the PAM authorization</dd> 
<dt>5</dt> 
<dd>service is also set when the system is created.</dd>
</dl> <h3>papplSystemSetDefaultPrinterID</h3>
<p>Set the &quot;default-printer-id&quot; value.</p>

<pre>void papplSystemSetDefaultPrinterID (
    pappl_system_t *system,
    int default_printer_id
);</pre>
<p>This function sets the default printer using its unique positive integer identifier.</p> <h3>papplSystemSetEventCallback</h3>
<p>Set a callback for monitoring system events.</p>

<pre>void papplSystemSetEventCallback (
    pappl_system_t *system,
    pappl_event_cb_t event_cb,
    void *event_data
);</pre>
<p>This function sets a callback function to receive event notifications from the system.</p> <h3>papplSystemSetFooterHTML</h3>
<p>Set the footer HTML for the web interface.</p>

<pre>void papplSystemSetFooterHTML (
    pappl_system_t *system,
    const char *html
);</pre>
<p>This function sets the footer HTML for the web interface.</p>
<dl> 
<dt>5</dt> 
<dd>Note: The footer HTML can only be set prior to calling</dd> 
<dt>5</dt> 
<dd><i>papplSystemRun</i>.</dd>
</dl> <h3>papplSystemSetGeoLocation</h3>
<p>Set the geographic location string.</p>

<pre>void papplSystemSetGeoLocation (
    pappl_system_t *system,
    const char *value
);</pre>
<p>This function sets the geographic location of the system as a &quot;geo:&quot; URI. If <b>NULL</b>, the location is cleared.</p> <h3>papplSystemSetHostName</h3>
<p>Set the system hostname.</p>

<pre>void papplSystemSetHostName (
    pappl_system_t *system,
    const char *value
);</pre>
<p>This function sets the system hostname. If <b>NULL</b>, the default hostname is used.</p> <h3>papplSystemSetLocation</h3>
<p>Set the system location string, if any.</p>

<pre>void papplSystemSetLocation (
    pappl_system_t *system,
    const char *value
);</pre>
<p>This function sets the human-readable location of the system. If <b>NULL</b>, the location is cleared.</p> <h3>papplSystemSetLogLevel</h3>
<p>Set the system log level</p>

<pre>void papplSystemSetLogLevel (
    pappl_system_t *system,
    pappl_loglevel_t loglevel
);</pre>
<p>This function sets the log level as an enumeration.</p> <h3>papplSystemSetMIMECallback</h3>
<p>Set the MIME typing callback for the system.</p>

<pre>void papplSystemSetMIMECallback (
    pappl_system_t *system,
    pappl_mime_cb_t cb,
    void *data
);</pre>
<p>This function sets a custom MIME typing callback for the system. The MIME typing callback extends the built-in MIME typing support for other media types that are supported by the application, typically vendor print formats.</p>
<p>The callback function receives a buffer containing the initial bytes of the document data, the length of the buffer, and the callback data. It can then return <b>NULL</b> if the content is not recognized or a constant string containing the MIME media type, for example &quot;application/vnd.hp-pcl&quot; for HP PCL print data.</p> <h3>papplSystemSetMaxClients</h3>
<p>Set the maximum number of clients.</p>

<pre>void papplSystemSetMaxClients (
    pappl_system_t *system,
    int max_clients
);</pre>
<p>This function sets the maximum number of simultaneous clients that are allowed by the system from 0 (auto) to 32768 (half of the available TCP port numbers).</p>
<p>The default maximum number of clients is based on available system resources.</p> <h3>papplSystemSetMaxImageSize</h3>
<p>Set the maximum allowed JPEG/PNG image sizes.</p>

<pre>void papplSystemSetMaxImageSize (
    pappl_system_t *system,
    size_t max_size,
    int max_width,
    int max_height
);</pre>
<p>This function sets the maximum size allowed for JPEG and PNG images. The default limits are 16384x16384 and 1/10th the maximum memory the current process can use or 1GiB, whichever is less.</p> <h3>papplSystemSetMaxLogSize</h3>
<p>Set the maximum log file size in bytes.</p>

<pre>void papplSystemSetMaxLogSize (
    pappl_system_t *system,
    size_t maxsize
);</pre>
<p>This function sets the maximum log file size in bytes, which is only used when logging directly to a file. When the limit is reached, the current log file is renamed to &quot;filename.O&quot; and a new log file is created. Set the maximum size to <b>0</b> to disable log file rotation.</p>
<p>The default maximum log file size is 1MiB or <b>1048576</b> bytes.</p> <h3>papplSystemSetMaxSubscriptions</h3>
<p>Set the maximum number of event subscriptions.</p>

<pre>void papplSystemSetMaxSubscriptions (
    pappl_system_t *system,
    size_t max_subscriptions
);</pre>
<p>This function Sets the maximum number of event subscriptions that are allowed. A maximum of <b>0</b> means there is no limit.</p>
<p>The default maximum number of event subscriptions is <b>100</b>.</p> <h3>papplSystemSetNetworkCallbacks</h3>
<p>Set the network configuration callbacks.</p>

<pre>void papplSystemSetNetworkCallbacks (
    pappl_system_t *system,
    pappl_network_get_cb_t get_cb,
    pappl_network_set_cb_t set_cb,
    void *cb_data
);</pre>
<p>This function sets the network configuration callbacks for a system. The &quot;get&quot; callback reads the configuration of all network interfaces and stores them in an array of <i>pappl_network_t</i> structures that is passed to the callback. The &quot;set&quot; callback writes the configuration of all network interfaces and returns a boolean value indicating whether the configuration has been written successfully.</p> <h3>papplSystemSetNextPrinterID</h3>
<p>Set the next &quot;printer-id&quot; value.</p>

<pre>void papplSystemSetNextPrinterID (
    pappl_system_t *system,
    int next_printer_id
);</pre>
<p>This function sets the unique positive integer identifier that will be used for the next printer that is created. It is typically only called as part of restoring the state of a system.</p>
<dl> 
<dt>5</dt> 
<dd>Note: The next printer ID can only be set prior to calling</dd> 
<dt>5</dt> 
<dd><i>papplSystemRun</i>.</dd>
</dl> <h3>papplSystemSetOperationCallback</h3>
<p>Set the IPP operation callback.</p>

<pre>void papplSystemSetOperationCallback (
    pappl_system_t *system,
    pappl_ipp_op_cb_t cb,
    void *data
);</pre>
<p>This function sets a custom IPP operation handler for the system that is called for any IPP operations that are not handled by the built-in IPP services.</p>
<dl> 
<dt>5</dt> 
<dd>Note: The operation callback can only be set prior to calling</dd> 
<dt>5</dt> 
<dd><i>papplSystemRun</i>.</dd>
</dl> <h3>papplSystemSetOrganization</h3>
<p>Set the system organization string, if any.</p>

<pre>void papplSystemSetOrganization (
    pappl_system_t *system,
    const char *value
);</pre>
<p>This function sets the organization name for the system. If <b>NULL</b>, the name is cleared.</p> <h3>papplSystemSetOrganizationalUnit</h3>
<p>Set the system organizational unit <br/> string, if any.</p>

<pre>void papplSystemSetOrganizationalUnit (
    pappl_system_t *system,
    const char *value
);</pre>
<p>This function sets the organizational unit name for the system. If <b>NULL</b>, the name is cleared.</p> <h3>papplSystemSetPassword</h3>
<p>Set the access password hash string.</p>

<pre>void papplSystemSetPassword (
    pappl_system_t *system,
    const char *hash
);</pre>
<p>This function sets the hash for the web access password. The hash string is generated using the <i>papplSystemHashPassword</i> function.</p>
<dl> 
<dt>5</dt> 
<dd>Note: The access password is only used when the PAM authentication service</dd> 
<dt>5</dt> 
<dd>is not set.</dd>
</dl> <h3>papplSystemSetPrinterDrivers</h3>
<p>Set the list of drivers and the driver <br/> callbacks.</p>

<pre>void papplSystemSetPrinterDrivers (
    pappl_system_t *system,
    int num_drivers,
    pappl_pr_driver_t *drivers,
    pappl_pr_autoadd_cb_t autoadd_cb,
    pappl_pr_create_cb_t create_cb,
    pappl_pr_driver_cb_t driver_cb,
    void *data
);</pre>
<p>This function sets the lists of printer drivers, the optional auto-add callback function, the optional creation callback, and the required driver initialization callback function.</p>
<p>The auto-add callback (&quot;autoadd_cb&quot;) finds a compatible driver name for the specified printer. It is used when the client or user specifies the &quot;auto&quot; driver name, and for the &quot;autoadd&quot; sub-command for the <b>papplMainloop</b> API.</p>
<p>The creation callback (&quot;create_cb&quot;) is called at the end of printer creation to make any common changes or additions to a new printer. It is typically used to add extra web pages, add per-printer static resources, and/or initialize the contact and location information.</p>
<p>The driver initialization callback (&quot;driver_cb&quot;) is called to initialize the <b>pappl_pr_driver_data_t</b> structure, which provides all of the printer capabilities and callbacks for printing.</p> <h3>papplSystemSetSaveCallback</h3>
<p>Set the save callback.</p>

<pre>void papplSystemSetSaveCallback (
    pappl_system_t *system,
    pappl_save_cb_t cb,
    void *data
);</pre>
<p>This function sets a callback that is used to periodically save the current system state. Typically the callback function (&quot;cb&quot;) is <i>papplSystemSaveState</i> and the callback data (&quot;data&quot;) is the name of the state file:</p>

<pre>    papplSystemSetSaveCallback(system, (pappl_save_cb_t)papplSystemSaveState,
        (void *)filename);
</pre>

<dl> 
<dt>5</dt> 
<dd>Note: The save callback can only be set prior to calling</dd> 
<dt>5</dt> 
<dd><i>papplSystemRun</i>.</dd>
</dl> <h3>papplSystemSetUUID</h3>
<p>Set the system UUID.</p>

<pre>void papplSystemSetUUID (
    pappl_system_t *system,
    const char *value
);</pre>
<p>This function sets the system UUID value, overriding the default (generated) value. It is typically used when restoring the state of a previous incarnation of the system.</p>
<dl> 
<dt>5</dt> 
<dd>Note: The UUID can only be set prior to calling <i>papplSystemRun</i>.</dd>
</dl> <h3>papplSystemSetVersions</h3>
<p>Set the firmware names and versions.</p>

<pre>void papplSystemSetVersions (
    pappl_system_t *system,
    int num_versions,
    pappl_version_t *versions
);</pre>
<p>This function sets the names and versions of each firmware/software component of the printer application.</p> <h3>papplSystemSetWiFiCallbacks</h3>
<p>Set Wi-Fi callbacks.</p>

<pre>void papplSystemSetWiFiCallbacks (
    pappl_system_t *system,
    pappl_wifi_join_cb_t join_cb,
    pappl_wifi_list_cb_t list_cb,
    pappl_wifi_status_cb_t status_cb,
    void *data
);</pre>
<p>This function sets the 802.11 Wi-Fi interface callbacks for the system. The &quot;join_cb&quot; is used to join a Wi-Fi network, the &quot;list_cb&quot; is used to list available networks, and the &quot;status_cb&quot; is used to query the current Wi-Fi network connection status and Secure Set Identifier (SSID). The &quot;join_cb&quot; and &quot;status_cb&quot; functions are used to support getting and setting the IPP &quot;printer-wifi-state&quot;, &quot;printer-wifi-ssid&quot;, and &quot;printer-wifi-password&quot; attributes, while the &quot;list_cb&quot; function enables changing the Wi-Fi network from the network web interface, if enabled.</p>
<p>Note: The Wi-Fi callbacks can only be set prior to calling <i>papplSystemRun</i>.</p> <h3>papplSystemShutdown</h3>
<p>Shutdown the system.</p>

<pre>void papplSystemShutdown (
    pappl_system_t *system
);</pre>
<p>This function tells the system to perform an orderly shutdown of all printers and to terminate the main loop.</p> <h2>STRUCTURES</h2> <h3>pappl_network_s</h3>
<p>Network interface information</p>

<pre>struct pappl_network_s
{
  http_addr_t addr4;
  http_addr_t addr6;
  pappl_netconf_t config4;
  pappl_netconf_t config6;
  http_addr_t dns[2];
  char domain[64];
  http_addr_t gateway4;
  http_addr_t gateway6;
  char ident[256];
  http_addr_t linkaddr6;
  http_addr_t mask4;
  char name[64];
  unsigned prefix6;
  bool up;
};</pre> <h3>pappl_pr_driver_s</h3>
<p>Printer driver information</p>

<pre>struct pappl_pr_driver_s
{
  const char *description;
  const char *device_id;
  void *extension;
  const char *name;
};</pre> <h3>pappl_version_s</h3>
<p>Firmware version information</p>

<pre>struct pappl_version_s
{
  char name[64];
  char patches[64];
  char sversion[64];
  unsigned short version[4];
};</pre> <h3>pappl_wifi_s</h3>
<p>Wi-Fi status/configuration information</p>

<pre>struct pappl_wifi_s
{
  char ssid[128];
  pappl_wifi_state_t state;
};</pre> <h2>TYPES</h2> <h3>pappl_auth_cb_t</h3>
<p>Authentication callback</p>

<pre>typedef http_status_t (*pappl_auth_cb_t)(pappl_client_t *client, const char *group, gid_t groupid, void *cb_data);</pre> <h3>pappl_ipp_op_cb_t</h3>
<p>IPP operation callback function</p>

<pre>typedef bool (*pappl_ipp_op_cb_t)(pappl_client_t *client, void *data);</pre> <h3>pappl_mime_cb_t</h3>
<p>MIME typing callback function</p>

<pre>typedef const char * (*pappl_mime_cb_t)(const unsigned char *header, size_t headersize, void *data);</pre> <h3>pappl_mime_filter_cb_t</h3>
<p>Filter callback function</p>

<pre>typedef bool (*pappl_mime_filter_cb_t)(pappl_job_t *job, pappl_device_t *device, void *data);</pre> <h3>pappl_netconf_t</h3>
<p>Network configuration mode</p>

<pre>typedef enum pappl_netconf_e pappl_netconf_t;</pre> <h3>pappl_network_get_cb_t</h3>
<p>Get networks callback</p>

<pre>typedef size_t (*pappl_network_get_cb_t)(pappl_system_t *system, void *cb_data, size_t max_networks, pappl_network_t *networks);</pre> <h3>pappl_network_set_cb_t</h3>
<p>Set networks callback</p>

<pre>typedef bool (*pappl_network_set_cb_t)(pappl_system_t *system, void *cb_data, size_t num_networks, pappl_network_t *networks);</pre> <h3>pappl_network_t</h3>
<p>Network interface information</p>

<pre>typedef struct pappl_network_s pappl_network_t;</pre> <h3>pappl_pr_autoadd_cb_t</h3>
<p>Auto-add callback</p>

<pre>typedef const char * (*pappl_pr_autoadd_cb_t)(const char *device_info, const char *device_uri, const char *device_id, void *data);</pre> <h3>pappl_pr_create_cb_t</h3>
<p>Printer creation callback</p>

<pre>typedef void (*pappl_pr_create_cb_t)(pappl_printer_t *printer, void *data);</pre> <h3>pappl_pr_driver_cb_t</h3>
<p>Driver callback function</p>

<pre>typedef bool (*pappl_pr_driver_cb_t)(pappl_system_t *system, const char *driver_name, const char *device_uri, const char *device_id, pappl_pr_driver_data_t *driver_data, ipp_t **driver_attrs, void *data);</pre> <h3>pappl_pr_driver_t</h3>
<p>Printer driver information</p>

<pre>typedef struct pappl_pr_driver_s pappl_pr_driver_t;</pre> <h3>pappl_printer_cb_t</h3>
<p>Printer iterator callback function</p>

<pre>typedef void (*pappl_printer_cb_t)(pappl_printer_t *printer, void *data);</pre> <h3>pappl_resource_cb_t</h3>
<p>Dynamic resource callback function</p>

<pre>typedef bool (*pappl_resource_cb_t)(pappl_client_t *client, void *data);</pre> <h3>pappl_save_cb_t</h3>
<p>Save callback function</p>

<pre>typedef bool (*pappl_save_cb_t)(pappl_system_t *system, void *data);</pre> <h3>pappl_soptions_t</h3>
<p>Bitfield for system options</p>

<pre>typedef unsigned pappl_soptions_t;</pre> <h3>pappl_timer_cb_t</h3>
<p>Timer callback function</p>

<pre>typedef bool (*pappl_timer_cb_t)(pappl_system_t *system, void *cb_data);</pre> <h3>pappl_version_t</h3>
<p>Firmware version information</p>

<pre>typedef struct pappl_version_s pappl_version_t;</pre> <h3>pappl_wifi_join_cb_t</h3>
<p>Wi-Fi join callback</p>

<pre>typedef bool (*pappl_wifi_join_cb_t)(pappl_system_t *system, void *data, const char *ssid, const char *psk);</pre> <h3>pappl_wifi_list_cb_t</h3>
<p>Wi-Fi list callback</p>

<pre>typedef int (*pappl_wifi_list_cb_t)(pappl_system_t *system, void *data, cups_dest_t **ssids);</pre> <h3>pappl_wifi_state_t</h3>
<p>&quot;printer-wifi-state&quot; values</p>

<pre>typedef enum pappl_wifi_state_e pappl_wifi_state_t;</pre> <h3>pappl_wifi_status_cb_t</h3>
<p>Wi-Fi status callback</p>

<pre>typedef pappl_wifi_t * (*pappl_wifi_status_cb_t)(pappl_system_t *system, void *data, pappl_wifi_t *wifi_data);</pre> <h3>pappl_wifi_t</h3>
<p>Wi-Fi status/configuration information</p>

<pre>typedef struct pappl_wifi_s pappl_wifi_t;</pre> <h2>SEE ALSO</h2>
<p><b>pappl</b>(1), <b>pappl-client</b>(3), <b>pappl-device</b>(3), <b>pappl-job</b>(3), <b>pappl-log</b>(3), <b>pappl-mainline</b>(3), <b>pappl-makeresheader</b>(1), <b>pappl-printer</b>(3), <b>pappl-resource</b>(3), <b>pappl-system</b>(3), https://www.msweet.org/pappl</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2019-2022 by Michael R Sweet.</p>
<p><b>PAPPL</b> is licensed under the Apache License Version 2.0 with an (optional) exception to allow linking against GPL2/LGPL2 software (like older versions of CUPS), so it can be used <i>freely</i> in any project you'd like. See the files &quot;LICENSE&quot; and &quot;NOTICE&quot; in the source distribution for more information.</p>
