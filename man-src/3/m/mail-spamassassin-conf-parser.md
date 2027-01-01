---
title: "Mail::SpamAssassin::Conf::Parser(3)"
name: "mail-spamassassin-conf-parser"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mail-spamassassin-conf-parser/"
description: "Mail::SpamAssassin::Conf::Parser – parse SpamAssassin configuration"
---

<p>Mail::SpamAssassin::Conf::Parser – parse SpamAssassin configuration</p> <h2>SYNOPSIS</h2>
<pre><code>  (see Mail::SpamAssassin)</code></pre><h2>DESCRIPTION</h2>
<p>Mail::SpamAssassin is a module to identify spam using text analysis and several internet-based realtime blocklists.</p>
<p>This class is used internally by SpamAssassin to parse its configuration files. Please refer to the &quot;Mail::SpamAssassin&quot; documentation for public interfaces.</p> <h2>STRUCTURE OF A CONFIG BLOCK</h2>
<p>This is the structure of a config-setting block. Each is a hashref which may contain these keys:</p>
<dl> 
<dt>setting</dt> 
<dd>the name of the setting it modifies, e.g. &quot;required_score&quot;. this also doubles as the default for 'command' (below). THIS IS REQUIRED.</dd> 
<dt>command</dt> 
<dd>The command string used in the config file for this setting. Optional; 'setting' will be used for the command if this is omitted.</dd> 
<dt>aliases</dt> 
<dd>An [aryref] of other aliases for the same command. optional.</dd> 
<dt>type</dt> 
<dd>The type of this setting:  <pre> - $CONF_TYPE_NOARGS: must not have any argument, like &quot;clear_headers&quot;
 - $CONF_TYPE_STRING: string
 - $CONF_TYPE_NUMERIC: numeric value (float or int)
 - $CONF_TYPE_BOOL: boolean (0/no or 1/yes)
 - $CONF_TYPE_TEMPLATE: template, like &quot;report&quot;
 - $CONF_TYPE_ADDRLIST: list of mail addresses, like &quot;welcomelist_from&quot;
 - $CONF_TYPE_HASH_KEY_VALUE: hash key/value pair, like &quot;describe&quot; or tflags
 - $CONF_TYPE_STRINGLIST list of strings, stored as an array
 - $CONF_TYPE_IPADDRLIST list of IP addresses, stored as an array of SA::NetSet
 - $CONF_TYPE_DURATION a nonnegative time interval in seconds - a numeric value
                      (float or int), optionally suffixed by a time unit (s, m,
                      h, d, w), seconds are implied if unit is missing
    </pre> <p>If this is set, and a 'code' block does not already exist, a 'code' block is assigned based on the type.</p> <p>In addition, the SpamAssassin test suite will validate that the settings do not 'leak' between users.</p> <p>Note that $CONF_TYPE_HASH_KEY_VALUE-type settings require that the value be non-empty, otherwise they'll produce a warning message.</p> </dd> 
<dt>code</dt> 
<dd>A subroutine to deal with the setting. ONE OF <b>code</b> OR <b>type</b> IS REQUIRED. The arguments passed to the function are &quot;($self, $key, $value, $line)&quot;, where $key is the setting (*not* the command), $value is the value string, and $line is the entire line. <p>There are two special return values that the <b>code</b> subroutine may return to signal that there is an error in the configuration:</p> <p>$Mail::SpamAssassin::Conf::MISSING_REQUIRED_VALUE -- this setting requires that a value be set, but one was not provided.</p> <p>$Mail::SpamAssassin::Conf::INVALID_VALUE -- this setting requires a value from a set of 'valid' values, but the user provided an invalid one.</p> <p>$Mail::SpamAssassin::Conf::INVALID_HEADER_FIELD_NAME -- this setting requires a syntactically valid header field name, but the user provided an invalid one.</p> <p>Any other values -- including &quot;undef&quot; -- returned from the subroutine are considered to mean 'success'.</p> <p>It is good practice to set a 'type', if possible, describing how your settings are stored on the Conf object; this allows the SpamAssassin test suite to validate that the settings do not 'leak' between users.</p> </dd> 
<dt>default</dt> 
<dd>The default value for the setting. may be omitted if the default value is a non-scalar type, which should be set in the Conf ctor. note for path types: using &quot;__userstate__&quot; is recommended for defaults, as it allows Mail::SpamAssassin module users who set that configuration setting, to receive the correct values.</dd> 
<dt>is_priv</dt> 
<dd>Set to 1 if this setting requires 'allow_user_rules' when run from spamd.</dd> 
<dt>is_admin</dt> 
<dd>Set to 1 if this setting can only be set in the system-wide config when run from spamd. (All settings can be used by local programs run directly by the user.)</dd>
</dl>
