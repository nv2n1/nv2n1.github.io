---
title: "YAML::PP::Common(3)"
name: "yaml-pp-common"
section: "3"
letter: "y"
url: "/docs/linux/man/3-yaml-pp-common/"
description: "YAML::PP::Common – Constants and common functions"
---

<p>YAML::PP::Common – Constants and common functions</p> <h2>SYNOPSIS</h2>
<pre><code>    use YAML::PP::Common ':STYLES';
    # or
    use YAML::PP::Common qw/
        YAML_ANY_SCALAR_STYLE YAML_PLAIN_SCALAR_STYLE
        YAML_SINGLE_QUOTED_SCALAR_STYLE YAML_DOUBLE_QUOTED_SCALAR_STYLE
        YAML_LITERAL_SCALAR_STYLE YAML_FOLDED_SCALAR_STYLE
        YAML_QUOTED_SCALAR_STYLE
        YAML_ANY_SEQUENCE_STYLE
        YAML_BLOCK_SEQUENCE_STYLE YAML_FLOW_SEQUENCE_STYLE
        YAML_ANY_MAPPING_STYLE
        YAML_BLOCK_MAPPING_STYLE YAML_FLOW_MAPPING_STYLE
    /;
    use YAML::PP::Common ':PRESERVE';
    # or
    use YAML::PP::Common qw/
        PRESERVE_ALL PRESERVE_ORDER PRESERVE_SCALAR_STYLE PRESERVE_FLOW_STYLE
        PRESERVE_ALIAS
    /:</code></pre><h2>DESCRIPTION</h2>
<p>This module provides common constants and functions for modules working with YAML::PP events.</p> <h2>FUNCTIONS</h2>
<dl> 
<dt>event_to_test_suite</dt> 
<dd> <pre>    my $string = YAML::PP::Common::event_to_test_suite($event_prom_parser);
    </pre> <p>For examples of the returned format look into this distributions's directory &quot;yaml-test-suite&quot; which is a copy of &lt;https://github.com/yaml/yaml-test-suite&gt;.</p> </dd> 
<dt>test_suite_to_event</dt> 
<dd> <pre>    my $event = YAML::PP::Common::test_suite_to_event($str);
    </pre> <p>Turns an event string in test suite format into an event hashref. Not complete yet.</p> </dd>
</dl>
