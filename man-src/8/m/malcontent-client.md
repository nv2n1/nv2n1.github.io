---
title: "malcontent-client(8)"
name: "malcontent-client"
section: "8"
letter: "m"
url: "/docs/linux/man/8-malcontent-client/"
description: "malcontent-client – Parental Controls Access Utility"
---

<p>malcontent-client – Parental Controls Access Utility</p> <h2>SYNOPSIS</h2>
<p>malcontent-client get-app-filter [-q] [-n] [USER]</p><p>malcontent-client check-app-filter [-q] [-n] [USER] ARG</p><p>malcontent-client set-app-filter [-q] [-n] [USER] ARG</p><p>malcontent-client oars-section [-q] [-n] [USER] SECTION</p><p>malcontent-client get-session-limits [-q] [-n] [USER]</p><p>malcontent-client set-session-limits [-q] [-n] [USER] LIMIT-TYPE</p><p>malcontent-client monitor [-q] [USER]</p><p>malcontent-client record-usage [-q] USAGE-ENTRIES</p><p>malcontent-client query-usage [-q] USER RECORD-TYPE IDENTIFIER</p><p>malcontent-client get-estimated-times [-q] RECORD-TYPE</p><p>malcontent-client request-extension [-q] RECORD-TYPE IDENTIFIER [DURATION]</p><p>malcontent-client get-web-filter [-q] [-n] [USER]</p><p>malcontent-client set-web-filter [-q] [-n] [USER] ARG</p><p>malcontent-client update-web-filters [-q] [-n] [USER]</p><p>malcontent-client dump-web-filters [-q] [-n] [USER]</p><h2>DESCRIPTION</h2>
<p><b>malcontent-client</b> is a utility for querying and updating the parental controls settings for users on the system. It will typically require administrator access to do anything more than query the current user’s parental controls.</p>
<p>It communicates with accounts-service, which stores parental controls data.</p>
<p>Its first argument is a command to run. The supported commands are documented below.</p>
<p>The command line API and output format are unstable and likely to change in future versions of <b>malcontent-client</b>.</p> <h2><b>get-app-filter</b> OPTIONS</h2>
<p>Get the app filter for a user. For example:</p>
<p># malcontent-client get-app-filter timmy</p>
<dl> 
<dt><b>USER</b></dt> 
<dd>Username or ID of the user to get the app filter for. If not specified, the current user will be used by default.</dd> 
<dt><b>-q</b>, <b>--quiet</b></dt> 
<dd>Only output error messages, and no informational messages, as the operation progresses. (Default: Output informational messages.)</dd> 
<dt><b>-n</b>, <b>--no-interactive</b></dt> 
<dd>Do not allow interactive authorization with polkit. If this is needed to complete the operation, the operation will fail. (Default: Allow interactive authorization.)</dd>
</dl> <h2><b>check-app-filter</b> OPTIONS</h2>
<p>Check if a given program, content type or flatpak ref is permitted to be used by a user, according to their current app filter. For example:</p>
<p># malcontent-client check-app-filter timmy $(which gnome-calculator)</p><p># malcontent-client check-app-filter timmy x-scheme-handler/http</p>
<p># malcontent-client check-app-filter timmy app/com.realm667.WolfenDoom_Blade_of_Agony/x86_64/stable</p> <dl> 
<dt><b>USER</b></dt> 
<dd>Username or ID of the user to get the app filter for. If not specified, the current user will be used by default.</dd> 
<dt><b>ARG</b></dt> 
<dd>Path to a program, content type or flatpak ref to check against the app filter, to see if it is allowed for the specified user.</dd> 
<dt><b>-q</b>, <b>--quiet</b></dt> 
<dd>Only output error messages, and no informational messages, as the operation progresses. (Default: Output informational messages.)</dd> 
<dt><b>-n</b>, <b>--no-interactive</b></dt> 
<dd>Do not allow interactive authorization with polkit. If this is needed to complete the operation, the operation will fail. (Default: Allow interactive authorization.)</dd>
</dl> <h2><b>set-app-filter</b> OPTIONS</h2>
<p>Set the app filter for a user, replacing all previous values in it. For example:</p>
<p># malcontent-client set-app-filter timmy \
<br/> --disallow-user-installation \
<br/> $(which gnome-calculator) \
<br/> x-scheme-handler/http \
<br/> app/com.realm667.WolfenDoom_Blade_of_Agony/x86_64/stable</p>
<dl> 
<dt><b>USER</b></dt> 
<dd>Username or ID of the user to set the app filter for. If not specified, the current user will be used by default.</dd> 
<dt><b>ARG</b></dt> 
<dd>Item to filter in the user’s app filter. This could either be an absolute path or flatpak ref of a program to block; a content type to block all programs handling that type; or an OARS <b>section=value</b> pair to block installation of apps with a more extreme rating for that OARS section. Multiple items may be specified, and they will replace the user’s current app filter in entirety. If zero items are specified, the app filter is cleared.</dd> 
<dt><b>--allow-user-installation</b></dt> 
<dd>Allow the user to install flatpaks to their user repository.</dd> 
<dt><b>--disallow-user-installation</b></dt> 
<dd>Disallow the user from installing flatpaks to their user repository.</dd> 
<dt><b>--allow-system-installation</b></dt> 
<dd>Allow the user to install flatpaks to the system repository.</dd> 
<dt><b>--disallow-system-installation</b></dt> 
<dd>Disallow the user from installing flatpaks to the system repository.</dd> 
<dt><b>-q</b>, <b>--quiet</b></dt> 
<dd>Only output error messages, and no informational messages, as the operation progresses. (Default: Output informational messages.)</dd> 
<dt><b>-n</b>, <b>--no-interactive</b></dt> 
<dd>Do not allow interactive authorization with polkit. If this is needed to complete the operation, the operation will fail. (Default: Allow interactive authorization.)</dd>
</dl> <h2><b>oars-section</b> OPTIONS</h2>
<p>Get the value set for a specific OARS section from the app filter of the given user. For example:</p>
<p># malcontent-client oars-section timmy language-profanity</p>
<dl> 
<dt><b>USER</b></dt> 
<dd>Username or ID of the user to get the OARS filter for. If not specified, the current user will be used by default.</dd> 
<dt><b>SECTION</b></dt> 
<dd>OARS section to get the restriction level of the given user for. For example, <b>language-profanity</b>.</dd> 
<dt><b>-q</b>, <b>--quiet</b></dt> 
<dd>Only output error messages, and no informational messages, as the operation progresses. (Default: Output informational messages.)</dd> 
<dt><b>-n</b>, <b>--no-interactive</b></dt> 
<dd>Do not allow interactive authorization with polkit. If this is needed to complete the operation, the operation will fail. (Default: Allow interactive authorization.)</dd>
</dl> <h2><b>get-session-limits</b> OPTIONS</h2>
<p>Get the session limits set for a user. For example:</p>
<p># malcontent-client get-session-limits timmy</p>
<dl> 
<dt><b>USER</b></dt> 
<dd>Username or ID of the user to get the session limits for. If not specified, the current user will be used by default.</dd> 
<dt><b>-q</b>, <b>--quiet</b></dt> 
<dd>Only output error messages, and no informational messages, as the operation progresses. (Default: Output informational messages.)</dd> 
<dt><b>-n</b>, <b>--no-interactive</b></dt> 
<dd>Do not allow interactive authorization with polkit. If this is needed to complete the operation, the operation will fail. (Default: Allow interactive authorization.)</dd> 
<dt><b>--now yyyy-mm-ddThh:mm:ssZ</b></dt> 
<dd>Check session limits (in particular, session expiry time) against the given date/time, provided in ISO 8601 format. (Default: Current date/time.)</dd>
</dl> <h2><b>set-session-limits</b> OPTIONS</h2>
<p>Set the session limits for a user, replacing its previous value completely. For example:</p>
<p># malcontent-client set-session-limits timmy \
<br/> daily-schedule \
<br/> --start-time 16:00 --end-time 18:00</p>
<dl> 
<dt><b>USER</b></dt> 
<dd>Username or ID of the user to set the app filter for. If not specified, the current user will be used by default.</dd> 
<dt><b>LIMIT-TYPE</b></dt> 
<dd>The type of session limit to use for this user. Possible values are:</dd>
</dl> <dl> 
<dt><b>none</b></dt> 
<dd>- No session limits.</dd> 
<dt><b>daily-schedule --start-time HH[:MM[:SS]] --end-time HH[:MM[:SS]]</b></dt> 
<dd>- Daily schedule with fixed start and end times. These must be provided as two arguments giving the time of day when the schedule starts and ends.</dd> 
<dt><b>daily-limit --daily-limit SECONDS</b></dt> 
<dd>- Daily limit on the overall active time using the computer for the day. This must be provided as a limit length in seconds.</dd>
</dl> <dl> 
<dt><b>-q</b>, <b>--quiet</b></dt> 
<dd>Only output error messages, and no informational messages, as the operation progresses. (Default: Output informational messages.)</dd> 
<dt><b>-n</b>, <b>--no-interactive</b></dt> 
<dd>Do not allow interactive authorization with polkit. If this is needed to complete the operation, the operation will fail. (Default: Allow interactive authorization.)</dd>
</dl> <h2><b>monitor</b> OPTIONS</h2>
<p>Monitor changes to any of the parental controls settings for a specific user. For example:</p>
<p># malcontent-client monitor timmy</p>
<dl> 
<dt><b>USER</b></dt> 
<dd>Username or ID of the user to monitor the parental controls for. If not specified, the current user will be used by default.</dd> 
<dt><b>-q</b>, <b>--quiet</b></dt> 
<dd>Only output error messages, and no informational messages, as the operation progresses. (Default: Output informational messages.)</dd>
</dl> <h2><b>record-usage</b> OPTIONS</h2>
<p>Record session or app usage times for the current user. For example:</p>
<p># malcontent-client record-usage 2025-04-22T08:00:00Z 2025-04-22T16:00:00Z login-session</p><p># malcontent-client record-usage 2025-04-22T08:00:00Z 2025-04-22T16:00:00Z app &quot;org.gnome.gedit&quot;</p> <dl> 
<dt><b>USAGE-ENTRIES</b></dt> 
<dd>One or more usage entries to add. Each entry is a set of four arguments:</dd>
</dl> <ul> <li>the start date and time of the usage period (in ISO 8601 format),</li> <li>the end date and time of the usage period (also in ISO 8601 format),</li> <li>the record type (<b>login-session</b> or <b>app</b>) and</li> <li>the record identifier (this must be the empty string for <b>login-session</b> records, and the app ID for <b>app</b> records).</li>
</ul><p>The final record identifier in the arguments list can be omitted if it’s empty.</p><dl> 
<dt><b>-q</b>, <b>--quiet</b></dt> 
<dd>Only output error messages, and no informational messages, as the operation progresses. (Default: Output informational messages.)</dd>
</dl> <h2><b>query-usage</b> OPTIONS</h2>
<p>Query session or app usage times for a given user. For example:</p>
<p># malcontent-client query-usage bob login-session &quot;&quot;</p><p># malcontent-client query-usage bob app &quot;org.gnome.gedit&quot;</p> <dl> 
<dt><b>USER</b></dt> 
<dd>Username or ID of the user to get the usage information for.</dd> 
<dt><b>RECORD-TYPE IDENTIFIER</b></dt> 
<dd>The record type and identifier to query for records of. See the documentation for the <b>record-usage</b> command for valid values.</dd> 
<dt><b>-q</b>, <b>--quiet</b></dt> 
<dd>Only output error messages, and no informational messages, as the operation progresses. (Default: Output informational messages.)</dd> 
<dt><b>-n</b>, <b>--no-interactive</b></dt> 
<dd>Do not allow interactive authorization with polkit. If this is needed to complete the operation, the operation will fail. (Default: Allow interactive authorization.)</dd>
</dl> <h2><b>get-estimated-times</b> OPTIONS</h2>
<p>Query the usage and session limits for the current user, to work out how much time is remaining in their session or for using apps. For example:</p>
<p># malcontent-client get-estimated-times login-session</p>
<dl> 
<dt><b>RECORD-TYPE</b></dt> 
<dd>Type of usage record to query for. This can be <b>login-session</b> or <b>app</b>.</dd> 
<dt><b>-q</b>, <b>--quiet</b></dt> 
<dd>Only output error messages, and no informational messages, as the operation progresses. (Default: Output informational messages.)</dd>
</dl> <h2><b>request-extension</b> OPTIONS</h2>
<p>Request an extension to the screen time limit for the current user, for their session or the specified app. For example:</p>
<p># malcontent-client request-extension login-session &quot;&quot;</p>
<dl> 
<dt><b>RECORD-TYPE IDENTIFIER</b></dt> 
<dd>The record type and identifier to request an extension for. See the documentation for the <b>record-usage</b> command for valid values.</dd> 
<dt><b>DURATION</b></dt> 
<dd>The duration of the extension to request (in seconds), or zero to allow the parent to choose the duration (typically this means until the end of today). (Default: Zero.)</dd> 
<dt><b>-q</b>, <b>--quiet</b></dt> 
<dd>Only output error messages, and no informational messages, as the operation progresses. (Default: Output informational messages.)</dd>
</dl> <h2><b>get-web-filter</b> OPTIONS</h2>
<p>Get the web filter for a user. For example:</p>
<p># malcontent-client get-web-filter timmy</p>
<dl> 
<dt><b>USER</b></dt> 
<dd>Username or ID of the user to get the web filter for. If not specified, the current user will be used by default.</dd> 
<dt><b>-q</b>, <b>--quiet</b></dt> 
<dd>Only output error messages, and no informational messages, as the operation progresses. (Default: Output informational messages.)</dd> 
<dt><b>-n</b>, <b>--no-interactive</b></dt> 
<dd>Do not allow interactive authorization with polkit. If this is needed to complete the operation, the operation will fail. (Default: Allow interactive authorization.)</dd>
</dl> <h2><b>set-web-filter</b> OPTIONS</h2>
<p>Set the web filter for a user, replacing all previous values in it. For example:</p>
<p># malcontent-client set-web-filter timmy \
<br/> --force-safe-search \
<br/> --filter-type block-list \
<br/> adult=https://v.firebog.net/hosts/Prigent-Adult.txt \
<br/> advertising=https://v.firebog.net/hosts/Prigent-Ads.txt \
<br/> reddit.com \
<br/> ~mastodon.social</p>
<dl> 
<dt><b>USER</b></dt> 
<dd>Username or ID of the user to set the web filter for. If not specified, the current user will be used by default.</dd> 
<dt><b>ARG</b></dt> 
<dd>Item to filter in the user’s web filter. This could either be an <b>id=filter-URI</b> pair, or an individual hostname to block. Either type of item may be prefixed with <b>~</b> (a tilde) to allow it rather than blocking it. A filter URI must point to a text file in the same format as <b>/etc/hosts</b> listing websites to filter. The associated ID is an arbitrary alphanumeric string used to track the filter over time, even if its canonical URI changes. Multiple items may be specified, and they will replace the user’s current web filter in entirety. If zero items are specified, the web filter is cleared.</dd> 
<dt><b>--force-safe-search</b></dt> 
<dd>Force ‘safe search’ mode to be enabled for known search engines and popular websites.</dd> 
<dt><b>--filter-type</b></dt> 
<dd>The type of web filter to use for this user. Possible values are:</dd>
</dl> <dl> 
<dt><b>none</b></dt> 
<dd>- No web filtering.</dd> 
<dt><b>block-list</b></dt> 
<dd>- Websites are allowed by default unless listed in one of the block lists. The websites in the allow lists are always allowed.</dd> 
<dt><b>allow-list</b></dt> 
<dd>- Websites are blocked by default unless listed in one of the allow lists. The block lists are ignored.</dd>
</dl> <dl> 
<dt><b>-q</b>, <b>--quiet</b></dt> 
<dd>Only output error messages, and no informational messages, as the operation progresses. (Default: Output informational messages.)</dd> 
<dt><b>-n</b>, <b>--no-interactive</b></dt> 
<dd>Do not allow interactive authorization with polkit. If this is needed to complete the operation, the operation will fail. (Default: Allow interactive authorization.)</dd>
</dl> <h2><b>update-web-filters</b> OPTIONS</h2>
<p>Download and update the compiled web filters for a specific user, or for all users. This will read the current web filter configuration for the user and update the compiled filter database using that configuration. For example:</p>
<p># malcontent-client update-web-filters timmy</p><p>To update the web filter configuration for a user, use <b>malcontent-client set-web-filter</b>.</p><dl> 
<dt><b>USER</b></dt> 
<dd>Username or ID of the user to update the web filters for. If not specified, the web filters will be updated for all users who have them set.</dd> 
<dt><b>-q</b>, <b>--quiet</b></dt> 
<dd>Only output error messages, and no informational messages, as the operation progresses. (Default: Output informational messages.)</dd> 
<dt><b>-n</b>, <b>--no-interactive</b></dt> 
<dd>Do not allow interactive authorization with polkit. If this is needed to complete the operation, the operation will fail. (Default: Allow interactive authorization.)</dd>
</dl> <h2><b>dump-web-filters</b> OPTIONS</h2>
<p>Dump the compiled web filters for a specific user, or for all users. These are the filter rules which are currently being used. For example:</p>
<p># malcontent-client dump-web-filters timmy</p>
<dl> 
<dt><b>USER</b></dt> 
<dd>Username or ID of the user to dump the web filters for. If not specified, the web filters will be dumped for all users who have them set.</dd> 
<dt><b>-q</b>, <b>--quiet</b></dt> 
<dd>Only output error messages, and no informational messages, as the operation progresses. (Default: Output informational messages.)</dd> 
<dt><b>-n</b>, <b>--no-interactive</b></dt> 
<dd>Do not allow interactive authorization with polkit. If this is needed to complete the operation, the operation will fail. (Default: Allow interactive authorization.)</dd>
</dl> <h2>ENVIRONMENT</h2>
<p><b>malcontent-client</b> supports the standard GLib environment variables for debugging. These variables are <b>not</b> intended to be used in production:</p>
<dl> 
<dt><i>$G_MESSAGES_DEBUG</i></dt> 
<dd>This variable can contain one or more debug domain names to display debug output for. The value <i>all</i> will enable all debug output. The default is for no debug output to be enabled.</dd>
</dl> <h2>EXIT STATUS</h2>
<p><b>malcontent-client</b> may return one of several error codes if it encounters problems.</p>
<dl> 
<dt>0</dt> 
<dd>No problems occurred. The utility ran and successfully queried the app filter. If running the <b>check-app-filter</b> command, the given path, content type or flatpak ref was allowed for the given user.</dd> 
<dt>1</dt> 
<dd>An invalid option was passed to <b>malcontent-client</b> on startup.</dd> 
<dt>2</dt> 
<dd>The current user was not authorized to query the app filter for the given user.</dd> 
<dt>3</dt> 
<dd>If running the <b>check-app-filter</b> command, the given path, content type or flatpak ref was <i>not</i> allowed for the given user.</dd> 
<dt>4</dt> 
<dd>Malcontent is disabled at the system level, and hence parental controls are not enabled or enforced.</dd> 
<dt>5</dt> 
<dd>An operation failed and no more specific error information is available.</dd> 
<dt>6</dt> 
<dd>The service was busy; try again shortly.</dd>
</dl> <h2>BUGS</h2>
<p>Any bugs which are found should be reported on the project website: <br/> <i>https://gitlab.freedesktop.org/pwithnall/malcontent/-/issues</i></p> <h2>AUTHOR</h2>
<p>Endless Mobile, Inc. Philip Withnall</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2018 Endless Mobile, Inc. Copyright © 2025 GNOME Foundation, Inc.</p>
