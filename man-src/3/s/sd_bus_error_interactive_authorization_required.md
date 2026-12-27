---
title: "SD_BUS_ERROR_INTERACTIVE_AUTHORIZATION_REQUIRED(3)"
name: "sd_bus_error_interactive_authorization_required"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sd_bus_error_interactive_authorization_required/"
description: "sd-bus-errors, SD_BUS_ERROR_FAILED, SD_BUS_ERROR_NO_MEMORY, SD_BUS_ERROR_SERVICE_UNKNOWN, SD_BUS_ERROR_NAME_HAS_NO_OWNER, SD_BUS_ERROR_NO_REPLY, SD_BUS_ERROR_IO_ERROR, SD_BUS_ERROR_BAD_ADDRESS, SD_BUS_ERROR_NOT_SUPPORTED, SD_BUS_ERROR_LIMITS_EXCEEDED, SD_BUS_ERROR_ACCESS_DENIED, SD_BUS_ERROR_AUTH_FAILED, SD_BUS_ERROR_NO_SERVER, SD_BUS_ERROR_TIMEOUT, SD_BUS_ERROR_NO_NETWORK, SD_BUS_ERROR_ADDRESS_IN_USE, SD_BUS_ERROR_DISCONNECTED, SD_BUS_ERROR_INVALID_ARGS, SD_BUS_ERROR_FILE_NOT_FOUND, SD_BUS_ERROR_FILE_EXISTS, SD_BUS_ERROR_UNKNOWN_METHOD, SD_BUS_ERROR_UNKNOWN_OBJECT, SD_BUS_ERROR_UNKNOWN_INTERFACE, SD_BUS_ERROR_UNKNOWN_PROPERTY, SD_BUS_ERROR_PROPERTY_READ_ONLY, SD_BUS_ERROR_UNIX_PROCESS_ID_UNKNOWN, SD_BUS_ERROR_INVALID_SIGNATURE, SD_BUS_ERROR_INCONSISTENT_MESSAGE, SD_BUS_ERROR_TIMED_OUT, SD_BUS_ERROR_MATCH_RULE_NOT_FOUND, SD_BUS_ERROR_MATCH_RULE_INVALID, SD_BUS_ERROR_INTERACTIVE_AUTHORIZATION_REQUIRED, SD_BUS_ERROR_INVALID_FILE_CONTENT, SD_BUS_ERROR_SELINUX_SECURITY_CONTEXT_UNKNOWN, SD_BUS_ERROR_OBJECT_PATH_IN_USE – Standard D-Bus error names"
---

<p>sd-bus-errors, SD_BUS_ERROR_FAILED, SD_BUS_ERROR_NO_MEMORY, SD_BUS_ERROR_SERVICE_UNKNOWN, SD_BUS_ERROR_NAME_HAS_NO_OWNER, SD_BUS_ERROR_NO_REPLY, SD_BUS_ERROR_IO_ERROR, SD_BUS_ERROR_BAD_ADDRESS, SD_BUS_ERROR_NOT_SUPPORTED, SD_BUS_ERROR_LIMITS_EXCEEDED, SD_BUS_ERROR_ACCESS_DENIED, SD_BUS_ERROR_AUTH_FAILED, SD_BUS_ERROR_NO_SERVER, SD_BUS_ERROR_TIMEOUT, SD_BUS_ERROR_NO_NETWORK, SD_BUS_ERROR_ADDRESS_IN_USE, SD_BUS_ERROR_DISCONNECTED, SD_BUS_ERROR_INVALID_ARGS, SD_BUS_ERROR_FILE_NOT_FOUND, SD_BUS_ERROR_FILE_EXISTS, SD_BUS_ERROR_UNKNOWN_METHOD, SD_BUS_ERROR_UNKNOWN_OBJECT, SD_BUS_ERROR_UNKNOWN_INTERFACE, SD_BUS_ERROR_UNKNOWN_PROPERTY, SD_BUS_ERROR_PROPERTY_READ_ONLY, SD_BUS_ERROR_UNIX_PROCESS_ID_UNKNOWN, SD_BUS_ERROR_INVALID_SIGNATURE, SD_BUS_ERROR_INCONSISTENT_MESSAGE, SD_BUS_ERROR_TIMED_OUT, SD_BUS_ERROR_MATCH_RULE_NOT_FOUND, SD_BUS_ERROR_MATCH_RULE_INVALID, SD_BUS_ERROR_INTERACTIVE_AUTHORIZATION_REQUIRED, SD_BUS_ERROR_INVALID_FILE_CONTENT, SD_BUS_ERROR_SELINUX_SECURITY_CONTEXT_UNKNOWN, SD_BUS_ERROR_OBJECT_PATH_IN_USE - Standard D-Bus error names</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;systemd/sd-bus.h&gt;
#define SD_BUS_ERROR_FAILED                  "org.freedesktop.DBus.Error.Failed"
#define SD_BUS_ERROR_NO_MEMORY               "org.freedesktop.DBus.Error.NoMemory"
#define SD_BUS_ERROR_SERVICE_UNKNOWN         "org.freedesktop.DBus.Error.ServiceUnknown"
#define SD_BUS_ERROR_NAME_HAS_NO_OWNER       "org.freedesktop.DBus.Error.NameHasNoOwner"
#define SD_BUS_ERROR_NO_REPLY                "org.freedesktop.DBus.Error.NoReply"
#define SD_BUS_ERROR_IO_ERROR                "org.freedesktop.DBus.Error.IOError"
#define SD_BUS_ERROR_BAD_ADDRESS             "org.freedesktop.DBus.Error.BadAddress"
#define SD_BUS_ERROR_NOT_SUPPORTED           "org.freedesktop.DBus.Error.NotSupported"
#define SD_BUS_ERROR_LIMITS_EXCEEDED         "org.freedesktop.DBus.Error.LimitsExceeded"
#define SD_BUS_ERROR_ACCESS_DENIED           "org.freedesktop.DBus.Error.AccessDenied"
#define SD_BUS_ERROR_AUTH_FAILED             "org.freedesktop.DBus.Error.AuthFailed"
#define SD_BUS_ERROR_NO_SERVER               "org.freedesktop.DBus.Error.NoServer"
#define SD_BUS_ERROR_TIMEOUT                 "org.freedesktop.DBus.Error.Timeout"
#define SD_BUS_ERROR_NO_NETWORK              "org.freedesktop.DBus.Error.NoNetwork"
#define SD_BUS_ERROR_ADDRESS_IN_USE          "org.freedesktop.DBus.Error.AddressInUse"
#define SD_BUS_ERROR_DISCONNECTED            "org.freedesktop.DBus.Error.Disconnected"
#define SD_BUS_ERROR_INVALID_ARGS            "org.freedesktop.DBus.Error.InvalidArgs"
#define SD_BUS_ERROR_FILE_NOT_FOUND          "org.freedesktop.DBus.Error.FileNotFound"
#define SD_BUS_ERROR_FILE_EXISTS             "org.freedesktop.DBus.Error.FileExists"
#define SD_BUS_ERROR_UNKNOWN_METHOD          "org.freedesktop.DBus.Error.UnknownMethod"
#define SD_BUS_ERROR_UNKNOWN_OBJECT          "org.freedesktop.DBus.Error.UnknownObject"
#define SD_BUS_ERROR_UNKNOWN_INTERFACE       "org.freedesktop.DBus.Error.UnknownInterface"
#define SD_BUS_ERROR_UNKNOWN_PROPERTY        "org.freedesktop.DBus.Error.UnknownProperty"
#define SD_BUS_ERROR_PROPERTY_READ_ONLY      "org.freedesktop.DBus.Error.PropertyReadOnly"
#define SD_BUS_ERROR_UNIX_PROCESS_ID_UNKNOWN "org.freedesktop.DBus.Error.UnixProcessIdUnknown"
#define SD_BUS_ERROR_INVALID_SIGNATURE       "org.freedesktop.DBus.Error.InvalidSignature"
#define SD_BUS_ERROR_INCONSISTENT_MESSAGE    "org.freedesktop.DBus.Error.InconsistentMessage"
#define SD_BUS_ERROR_TIMED_OUT               "org.freedesktop.DBus.Error.TimedOut"
#define SD_BUS_ERROR_MATCH_RULE_NOT_FOUND    "org.freedesktop.DBus.Error.MatchRuleNotFound"
#define SD_BUS_ERROR_MATCH_RULE_INVALID      "org.freedesktop.DBus.Error.MatchRuleInvalid"
#define SD_BUS_ERROR_INTERACTIVE_AUTHORIZATION_REQUIRED \
                                             "org.freedesktop.DBus.Error.InteractiveAuthorizationRequired"
#define SD_BUS_ERROR_INVALID_FILE_CONTENT    "org.freedesktop.DBus.Error.InvalidFileContent"
#define SD_BUS_ERROR_SELINUX_SECURITY_CONTEXT_UNKNOWN \
                                             "org.freedesktop.DBus.Error.SELinuxSecurityContextUnknown"
#define SD_BUS_ERROR_OBJECT_PATH_IN_USE      "org.freedesktop.DBus.Error.ObjectPathInUse"
      </code></pre><h2>DESCRIPTION</h2>
<p>In addition to the error names user programs define, D-Bus knows a number of generic, standardized error names that are listed below.</p>
<p>In addition to this list, in sd-bus, the special error namespace &quot;System.Error.&quot; is used to map arbitrary Linux system errors (as defined by <b><a href="/docs/linux/man/3-errno/">errno</a></b>(3)) to D-Bus errors and back. For example, the error <b>EUCLEAN</b> is mapped to &quot;System.Error.EUCLEAN&quot; and back.</p>
<p><b>SD_BUS_ERROR_FAILED</b></p>
<p>A generic error indication. See the error message for further details. This error name should be avoided, in favor of a more expressive error name.</p><p>Added in version 223.</p> <p><b>SD_BUS_ERROR_NO_MEMORY</b></p>
<p>A memory allocation failed, and the requested operation could not be completed.</p><p>Added in version 223.</p> <p><b>SD_BUS_ERROR_SERVICE_UNKNOWN</b></p>
<p>The contacted bus service is unknown and cannot be activated.</p><p>Added in version 223.</p> <p><b>SD_BUS_ERROR_NAME_HAS_NO_OWNER</b></p>
<p>The specified bus service name currently has no owner.</p><p>Added in version 223.</p> <p><b>SD_BUS_ERROR_NO_REPLY</b></p>
<p>A message did not receive a reply. This error is usually generated after a timeout.</p><p>Added in version 223.</p> <p><b>SD_BUS_ERROR_IO_ERROR</b></p>
<p>Generic input/output error, for example when accessing a socket or other I/O context.</p><p>Added in version 223.</p> <p><b>SD_BUS_ERROR_BAD_ADDRESS</b></p>
<p>The specified D-Bus bus address string is malformed.</p><p>Added in version 223.</p> <p><b>SD_BUS_ERROR_NOT_SUPPORTED</b></p>
<p>The requested operation is not supported on the local system.</p><p>Added in version 223.</p> <p><b>SD_BUS_ERROR_LIMITS_EXCEEDED</b></p>
<p>Some limited resource has been exhausted.</p><p>Added in version 223.</p> <p><b>SD_BUS_ERROR_ACCESS_DENIED</b></p>
<p>Access to a resource has been denied due to security restrictions.</p><p>Added in version 223.</p> <p><b>SD_BUS_ERROR_AUTH_FAILED</b></p>
<p>Authentication did not complete successfully.</p><p>Added in version 223.</p> <p><b>SD_BUS_ERROR_NO_SERVER</b></p>
<p>Unable to connect to the specified server.</p><p>Added in version 223.</p> <p><b>SD_BUS_ERROR_TIMEOUT</b></p>
<p>An operation timed out. Note that method calls which timeout generate a <b>SD_BUS_ERROR_NO_REPLY</b>.</p><p>Added in version 223.</p> <p><b>SD_BUS_ERROR_NO_NETWORK</b></p>
<p>No network available to execute requested network operation on.</p><p>Added in version 223.</p> <p><b>SD_BUS_ERROR_ADDRESS_IN_USE</b></p>
<p>The specified network address is already being listened on.</p><p>Added in version 223.</p> <p><b>SD_BUS_ERROR_DISCONNECTED</b></p>
<p>The connection has been terminated.</p><p>Added in version 223.</p> <p><b>SD_BUS_ERROR_INVALID_ARGS</b></p>
<p>One or more invalid arguments have been passed.</p><p>Added in version 223.</p> <p><b>SD_BUS_ERROR_FILE_NOT_FOUND</b></p>
<p>The requested file could not be found.</p><p>Added in version 223.</p> <p><b>SD_BUS_ERROR_FILE_EXISTS</b></p>
<p>The requested file already exists.</p><p>Added in version 223.</p> <p><b>SD_BUS_ERROR_UNKNOWN_METHOD</b></p>
<p>The requested method does not exist in the selected interface.</p><p>Added in version 223.</p> <p><b>SD_BUS_ERROR_UNKNOWN_OBJECT</b></p>
<p>The requested object does not exist in the selected service.</p><p>Added in version 223.</p> <p><b>SD_BUS_ERROR_UNKNOWN_INTERFACE</b></p>
<p>The requested interface does not exist on the selected object.</p><p>Added in version 223.</p> <p><b>SD_BUS_ERROR_UNKNOWN_PROPERTY</b></p>
<p>The requested property does not exist in the selected interface.</p><p>Added in version 223.</p> <p><b>SD_BUS_ERROR_PROPERTY_READ_ONLY</b></p>
<p>A write operation was requested on a read-only property.</p><p>Added in version 223.</p> <p><b>SD_BUS_ERROR_UNIX_PROCESS_ID_UNKNOWN</b></p>
<p>The requested PID is not known.</p><p>Added in version 223.</p> <p><b>SD_BUS_ERROR_INVALID_SIGNATURE</b></p>
<p>The specified message signature is not valid.</p><p>Added in version 223.</p> <p><b>SD_BUS_ERROR_INCONSISTENT_MESSAGE</b></p>
<p>The passed message does not validate correctly.</p><p>Added in version 223.</p> <p><b>SD_BUS_ERROR_MATCH_RULE_NOT_FOUND</b></p>
<p>The specified match rule does not exist.</p><p>Added in version 223.</p> <p><b>SD_BUS_ERROR_MATCH_RULE_INVALID</b></p>
<p>The specified match rule is invalid.</p><p>Added in version 223.</p> <p><b>SD_BUS_ERROR_INTERACTIVE_AUTHORIZATION_REQUIRED</b></p>
<p>Access to the requested operation is not permitted. However, it might be available after interactive authentication. This is usually returned by method calls supporting a framework for additional interactive authorization, when interactive authorization was not enabled with the <b>sd_bus_message_set_allow_interactive_authorization</b>(3) for the method call message.</p><p>Added in version 223.</p> <h2>NOTES</h2>
<p>Functions described here are available as a shared library, which can be compiled against and linked to with the <b>libsystemd</b> <b><a href="/docs/linux/man/1-pkg-config/">pkg-config</a></b>(1) file.</p>
<p>The code described here uses <b><a href="/docs/linux/man/3-getenv/">getenv</a></b>(3), which is declared to be not multi-thread-safe. This means that the code calling the functions described here must not call <b><a href="/docs/linux/man/3-setenv/">setenv</a></b>(3) from a parallel thread. It is recommended to only do calls to <b>setenv()</b> from an early phase of the program when no other threads have been started.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-systemd/">systemd</a></b>(1), <b>libsystemd</b>(3), <b>sd-bus</b>(3), <b>sd_bus_error</b>(3), <b>sd_bus_message_set_allow_interactive_authorization</b>(3), <b><a href="/docs/linux/man/3-errno/">errno</a></b>(3), <b><a href="/docs/linux/man/3-strerror_r/">strerror_r</a></b>(3)</p>
