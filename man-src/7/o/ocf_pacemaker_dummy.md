---
title: "ocf_pacemaker_dummy(7)"
name: "ocf_pacemaker_dummy"
section: "7"
letter: "o"
url: "/docs/linux/man/7-ocf_pacemaker_dummy/"
description: "ocf_pacemaker_Dummy – Example stateless resource agent"
---

<p>ocf_pacemaker_Dummy – Example stateless resource agent</p> <h2>SYNOPSIS</h2>
<p>[OCF_RESKEY_state=string] [OCF_RESKEY_passwd=string] [OCF_RESKEY_fake=string] [OCF_RESKEY_op_sleep=string] [OCF_RESKEY_fail_start_on=string] [OCF_RESKEY_envfile=string]</p><p>Dummy [start | stop | monitor | reload | reload-agent | migrate_to | migrate_from | validate-all | meta-data]</p><h2>DESCRIPTION</h2>
<p>This is a dummy OCF resource agent. It does absolutely nothing except keep track of whether it is running or not, and can be configured so that actions fail or take a long time. Its purpose is primarily for testing, and to serve as a template for resource agent writers.</p> <h2>SUPPORTED PARAMETERS</h2>
<p><b>OCF_RESKEY_state</b> = string [/Dummy-.state]</p>
<p>State file</p><p>Location to store the resource state in.</p> <p><b>OCF_RESKEY_passwd</b> = string []</p>
<p>Password</p><p>Fake password field</p> <p><b>OCF_RESKEY_fake</b> = string [dummy]</p>
<p>Fake attribute that can be changed to cause an agent reload</p><p>Fake attribute that can be changed to cause an agent reload</p> <p><b>OCF_RESKEY_op_sleep</b> = string [0]</p>
<p>Operation sleep duration in seconds.</p><p>Number of seconds to sleep during operations. This can be used to test how the cluster reacts to operation timeouts.</p> <p><b>OCF_RESKEY_fail_start_on</b> = string []</p>
<p>Report bogus start failure on specified host</p><p>Start, migrate_from, and reload-agent actions will return failure if running on the host specified here, but the resource will run successfully anyway (future monitor calls will find it running). This can be used to test on-fail=ignore.</p> <p><b>OCF_RESKEY_envfile</b> = string []</p>
<p>Environment dump file</p><p>If this is set, the environment will be dumped to this file for every call.</p> <h2>AUTHOR</h2>
<p><b>Andrew Beekhof</b> &lt;andrew@beekhof.net&gt;</p>
<p>Author.</p>
