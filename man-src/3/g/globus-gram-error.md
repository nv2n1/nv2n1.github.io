---
title: "Globus::GRAM::Error(3)"
name: "globus-gram-error"
section: "3"
letter: "g"
url: "/docs/linux/man/3-globus-gram-error/"
description: "Globus::GRAM::Error – GRAM Protocol Error Constants"
---

<p>Globus::GRAM::Error – GRAM Protocol Error Constants</p> <h2>DESCRIPTION</h2>
<p>The Globus::GRAM::Error module defines symbolic names for the Error constants in the GRAM Protocol.</p>
<p>The Globus::GRAM::Error module methods return an object consisting of an integer error code, and (optionally) a string explaining the error.</p> <h3>Methods</h3>
<dl> 
<dt>$error = new Globus::GRAM::Error($number, $string);</dt> 
<dd>Create a new error object with the given error number and string description. This is called by the error-specific factory methods described below.</dd> 
<dt>$error-&gt;<i>string()</i></dt> 
<dd>Return the error string associated with a Globus::GRAM::Error object.</dd> 
<dt>$error-&gt;<i>value()</i></dt> 
<dd>Return the integer error code associated with a Globus::GRAM::Error object.</dd> 
<dt>$error = <i>Globus::GRAM::Error::PARAMETER_NOT_SUPPORTED()</i></dt> 
<dd>Create a new PARAMETER_NOT_SUPPORTED GRAM error.</dd> 
<dt>$error = <i>Globus::GRAM::Error::INVALID_REQUEST()</i></dt> 
<dd>Create a new INVALID_REQUEST GRAM error.</dd> 
<dt>$error = <i>Globus::GRAM::Error::NO_RESOURCES()</i></dt> 
<dd>Create a new NO_RESOURCES GRAM error.</dd> 
<dt>$error = <i>Globus::GRAM::Error::BAD_DIRECTORY()</i></dt> 
<dd>Create a new BAD_DIRECTORY GRAM error.</dd> 
<dt>$error = <i>Globus::GRAM::Error::EXECUTABLE_NOT_FOUND()</i></dt> 
<dd>Create a new EXECUTABLE_NOT_FOUND GRAM error.</dd> 
<dt>$error = <i>Globus::GRAM::Error::INSUFFICIENT_FUNDS()</i></dt> 
<dd>Create a new INSUFFICIENT_FUNDS GRAM error.</dd> 
<dt>$error = <i>Globus::GRAM::Error::AUTHORIZATION()</i></dt> 
<dd>Create a new AUTHORIZATION GRAM error.</dd> 
<dt>$error = <i>Globus::GRAM::Error::USER_CANCELLED()</i></dt> 
<dd>Create a new USER_CANCELLED GRAM error.</dd> 
<dt>$error = <i>Globus::GRAM::Error::SYSTEM_CANCELLED()</i></dt> 
<dd>Create a new SYSTEM_CANCELLED GRAM error.</dd> 
<dt>$error = <i>Globus::GRAM::Error::PROTOCOL_FAILED()</i></dt> 
<dd>Create a new PROTOCOL_FAILED GRAM error.</dd> 
<dt>$error = <i>Globus::GRAM::Error::STDIN_NOT_FOUND()</i></dt> 
<dd>Create a new STDIN_NOT_FOUND GRAM error.</dd> 
<dt>$error = <i>Globus::GRAM::Error::CONNECTION_FAILED()</i></dt> 
<dd>Create a new CONNECTION_FAILED GRAM error.</dd> 
<dt>$error = <i>Globus::GRAM::Error::INVALID_MAXTIME()</i></dt> 
<dd>Create a new INVALID_MAXTIME GRAM error.</dd> 
<dt>$error = <i>Globus::GRAM::Error::INVALID_COUNT()</i></dt> 
<dd>Create a new INVALID_COUNT GRAM error.</dd> 
<dt>$error = <i>Globus::GRAM::Error::NULL_SPECIFICATION_TREE()</i></dt> 
<dd>Create a new NULL_SPECIFICATION_TREE GRAM error.</dd> 
<dt>$error = <i>Globus::GRAM::Error::JM_FAILED_ALLOW_ATTACH()</i></dt> 
<dd>Create a new JM_FAILED_ALLOW_ATTACH GRAM error.</dd> 
<dt>$error = <i>Globus::GRAM::Error::JOB_EXECUTION_FAILED()</i></dt> 
<dd>Create a new JOB_EXECUTION_FAILED GRAM error.</dd> 
<dt>$error = <i>Globus::GRAM::Error::INVALID_PARADYN()</i></dt> 
<dd>Create a new INVALID_PARADYN GRAM error.</dd> 
<dt>$error = <i>Globus::GRAM::Error::INVALID_JOBTYPE()</i></dt> 
<dd>Create a new INVALID_JOBTYPE GRAM error.</dd> 
<dt>$error = <i>Globus::GRAM::Error::INVALID_GRAM_MYJOB()</i></dt> 
<dd>Create a new INVALID_GRAM_MYJOB GRAM error.</dd> 
<dt>$error = <i>Globus::GRAM::Error::BAD_SCRIPT_ARG_FILE()</i></dt> 
<dd>Create a new BAD_SCRIPT_ARG_FILE GRAM error.</dd> 
<dt>$error = <i>Globus::GRAM::Error::ARG_FILE_CREATION_FAILED()</i></dt> 
<dd>Create a new ARG_FILE_CREATION_FAILED GRAM error.</dd> 
<dt>$error = <i>Globus::GRAM::Error::INVALID_JOBSTATE()</i></dt> 
<dd>Create a new INVALID_JOBSTATE GRAM error.</dd> 
<dt>$error = <i>Globus::GRAM::Error::INVALID_SCRIPT_REPLY()</i></dt> 
<dd>Create a new INVALID_SCRIPT_REPLY GRAM error.</dd> 
<dt>$error = <i>Globus::GRAM::Error::INVALID_SCRIPT_STATUS()</i></dt> 
<dd>Create a new INVALID_SCRIPT_STATUS GRAM error.</dd> 
<dt>$error = <i>Globus::GRAM::Error::JOBTYPE_NOT_SUPPORTED()</i></dt> 
<dd>Create a new JOBTYPE_NOT_SUPPORTED GRAM error.</dd> 
<dt>$error = <i>Globus::GRAM::Error::UNIMPLEMENTED()</i></dt> 
<dd>Create a new UNIMPLEMENTED GRAM error.</dd> 
<dt>$error = <i>Globus::GRAM::Error::TEMP_SCRIPT_FILE_FAILED()</i></dt> 
<dd>Create a new TEMP_SCRIPT_FILE_FAILED GRAM error.</dd> 
<dt>$error = <i>Globus::GRAM::Error::USER_PROXY_NOT_FOUND()</i></dt> 
<dd>Create a new USER_PROXY_NOT_FOUND GRAM error.</dd> 
<dt>$error = <i>Globus::GRAM::Error::OPENING_USER_PROXY()</i></dt> 
<dd>Create a new OPENING_USER_PROXY GRAM error.</dd> 
<dt>$error = <i>Globus::GRAM::Error::JOB_CANCEL_FAILED()</i></dt> 
<dd>Create a new JOB_CANCEL_FAILED GRAM error.</dd> 
<dt>$error = <i>Globus::GRAM::Error::MALLOC_FAILED()</i></dt> 
<dd>Create a new MALLOC_FAILED GRAM error.</dd> 
<dt>$error = <i>Globus::GRAM::Error::DUCT_INIT_FAILED()</i></dt> 
<dd>Create a new DUCT_INIT_FAILED GRAM error.</dd> 
<dt>$error = <i>Globus::GRAM::Error::DUCT_LSP_FAILED()</i></dt> 
<dd>Create a new DUCT_LSP_FAILED GRAM error.</dd> 
<dt>$error = <i>Globus::GRAM::Error::INVALID_HOST_COUNT()</i></dt> 
<dd>Create a new INVALID_HOST_COUNT GRAM error.</dd> 
<dt>$error = <i>Globus::GRAM::Error::UNSUPPORTED_PARAMETER()</i></dt> 
<dd>Create a new UNSUPPORTED_PARAMETER GRAM error.</dd> 
<dt>$error = <i>Globus::GRAM::Error::INVALID_QUEUE()</i></dt> 
<dd>Create a new INVALID_QUEUE GRAM error.</dd> 
<dt>$error = <i>Globus::GRAM::Error::INVALID_PROJECT()</i></dt> 
<dd>Create a new INVALID_PROJECT GRAM error.</dd> 
<dt>$error = <i>Globus::GRAM::Error::RSL_EVALUATION_FAILED()</i></dt> 
<dd>Create a new RSL_EVALUATION_FAILED GRAM error.</dd> 
<dt>$error = <i>Globus::GRAM::Error::BAD_RSL_ENVIRONMENT()</i></dt> 
<dd>Create a new BAD_RSL_ENVIRONMENT GRAM error.</dd> 
<dt>$error = <i>Globus::GRAM::Error::DRYRUN()</i></dt> 
<dd>Create a new DRYRUN GRAM error.</dd> 
<dt>$error = <i>Globus::GRAM::Error::ZERO_LENGTH_RSL()</i></dt> 
<dd>Create a new ZERO_LENGTH_RSL GRAM error.</dd> 
<dt>$error = <i>Globus::GRAM::Error::STAGING_EXECUTABLE()</i></dt> 
<dd>Create a new STAGING_EXECUTABLE GRAM error.</dd> 
<dt>$error = <i>Globus::GRAM::Error::STAGING_STDIN()</i></dt> 
<dd>Create a new STAGING_STDIN GRAM error.</dd> 
<dt>$error = <i>Globus::GRAM::Error::INVALID_JOB_MANAGER_TYPE()</i></dt> 
<dd>Create a new INVALID_JOB_MANAGER_TYPE GRAM error.</dd> 
<dt>$error = <i>Globus::GRAM::Error::BAD_ARGUMENTS()</i></dt> 
<dd>Create a new BAD_ARGUMENTS GRAM error.</dd> 
<dt>$error = <i>Globus::GRAM::Error::GATEKEEPER_MISCONFIGURED()</i></dt> 
<dd>Create a new GATEKEEPER_MISCONFIGURED GRAM error.</dd> 
<dt>$error = <i>Globus::GRAM::Error::BAD_RSL()</i></dt> 
<dd>Create a new BAD_RSL GRAM error.</dd> 
<dt>$error = <i>Globus::GRAM::Error::VERSION_MISMATCH()</i></dt> 
<dd>Create a new VERSION_MISMATCH GRAM error.</dd> 
<dt>$error = <i>Globus::GRAM::Error::RSL_ARGUMENTS()</i></dt> 
<dd>Create a new RSL_ARGUMENTS GRAM error.</dd> 
<dt>$error = <i>Globus::GRAM::Error::RSL_COUNT()</i></dt> 
<dd>Create a new RSL_COUNT GRAM error.</dd> 
<dt>$error = <i>Globus::GRAM::Error::RSL_DIRECTORY()</i></dt> 
<dd>Create a new RSL_DIRECTORY GRAM error.</dd> 
<dt>$error = <i>Globus::GRAM::Error::RSL_DRYRUN()</i></dt> 
<dd>Create a new RSL_DRYRUN GRAM error.</dd> 
<dt>$error = <i>Globus::GRAM::Error::RSL_ENVIRONMENT()</i></dt> 
<dd>Create a new RSL_ENVIRONMENT GRAM error.</dd> 
<dt>$error = <i>Globus::GRAM::Error::RSL_EXECUTABLE()</i></dt> 
<dd>Create a new RSL_EXECUTABLE GRAM error.</dd> 
<dt>$error = <i>Globus::GRAM::Error::RSL_HOST_COUNT()</i></dt> 
<dd>Create a new RSL_HOST_COUNT GRAM error.</dd> 
<dt>$error = <i>Globus::GRAM::Error::RSL_JOBTYPE()</i></dt> 
<dd>Create a new RSL_JOBTYPE GRAM error.</dd> 
<dt>$error = <i>Globus::GRAM::Error::RSL_MAXTIME()</i></dt> 
<dd>Create a new RSL_MAXTIME GRAM error.</dd> 
<dt>$error = <i>Globus::GRAM::Error::RSL_MYJOB()</i></dt> 
<dd>Create a new RSL_MYJOB GRAM error.</dd> 
<dt>$error = <i>Globus::GRAM::Error::RSL_PARADYN()</i></dt> 
<dd>Create a new RSL_PARADYN GRAM error.</dd> 
<dt>$error = <i>Globus::GRAM::Error::RSL_PROJECT()</i></dt> 
<dd>Create a new RSL_PROJECT GRAM error.</dd> 
<dt>$error = <i>Globus::GRAM::Error::RSL_QUEUE()</i></dt> 
<dd>Create a new RSL_QUEUE GRAM error.</dd> 
<dt>$error = <i>Globus::GRAM::Error::RSL_STDERR()</i></dt> 
<dd>Create a new RSL_STDERR GRAM error.</dd> 
<dt>$error = <i>Globus::GRAM::Error::RSL_STDIN()</i></dt> 
<dd>Create a new RSL_STDIN GRAM error.</dd> 
<dt>$error = <i>Globus::GRAM::Error::RSL_STDOUT()</i></dt> 
<dd>Create a new RSL_STDOUT GRAM error.</dd> 
<dt>$error = <i>Globus::GRAM::Error::OPENING_JOBMANAGER_SCRIPT()</i></dt> 
<dd>Create a new OPENING_JOBMANAGER_SCRIPT GRAM error.</dd> 
<dt>$error = <i>Globus::GRAM::Error::CREATING_PIPE()</i></dt> 
<dd>Create a new CREATING_PIPE GRAM error.</dd> 
<dt>$error = <i>Globus::GRAM::Error::FCNTL_FAILED()</i></dt> 
<dd>Create a new FCNTL_FAILED GRAM error.</dd> 
<dt>$error = <i>Globus::GRAM::Error::STDOUT_FILENAME_FAILED()</i></dt> 
<dd>Create a new STDOUT_FILENAME_FAILED GRAM error.</dd> 
<dt>$error = <i>Globus::GRAM::Error::STDERR_FILENAME_FAILED()</i></dt> 
<dd>Create a new STDERR_FILENAME_FAILED GRAM error.</dd> 
<dt>$error = <i>Globus::GRAM::Error::FORKING_EXECUTABLE()</i></dt> 
<dd>Create a new FORKING_EXECUTABLE GRAM error.</dd> 
<dt>$error = <i>Globus::GRAM::Error::EXECUTABLE_PERMISSIONS()</i></dt> 
<dd>Create a new EXECUTABLE_PERMISSIONS GRAM error.</dd> 
<dt>$error = <i>Globus::GRAM::Error::OPENING_STDOUT()</i></dt> 
<dd>Create a new OPENING_STDOUT GRAM error.</dd> 
<dt>$error = <i>Globus::GRAM::Error::OPENING_STDERR()</i></dt> 
<dd>Create a new OPENING_STDERR GRAM error.</dd> 
<dt>$error = <i>Globus::GRAM::Error::OPENING_CACHE_USER_PROXY()</i></dt> 
<dd>Create a new OPENING_CACHE_USER_PROXY GRAM error.</dd> 
<dt>$error = <i>Globus::GRAM::Error::OPENING_CACHE()</i></dt> 
<dd>Create a new OPENING_CACHE GRAM error.</dd> 
<dt>$error = <i>Globus::GRAM::Error::INSERTING_CLIENT_CONTACT()</i></dt> 
<dd>Create a new INSERTING_CLIENT_CONTACT GRAM error.</dd> 
<dt>$error = <i>Globus::GRAM::Error::CLIENT_CONTACT_NOT_FOUND()</i></dt> 
<dd>Create a new CLIENT_CONTACT_NOT_FOUND GRAM error.</dd> 
<dt>$error = <i>Globus::GRAM::Error::CONTACTING_JOB_MANAGER()</i></dt> 
<dd>Create a new CONTACTING_JOB_MANAGER GRAM error.</dd> 
<dt>$error = <i>Globus::GRAM::Error::INVALID_JOB_CONTACT()</i></dt> 
<dd>Create a new INVALID_JOB_CONTACT GRAM error.</dd> 
<dt>$error = <i>Globus::GRAM::Error::UNDEFINED_EXE()</i></dt> 
<dd>Create a new UNDEFINED_EXE GRAM error.</dd> 
<dt>$error = <i>Globus::GRAM::Error::CONDOR_ARCH()</i></dt> 
<dd>Create a new CONDOR_ARCH GRAM error.</dd> 
<dt>$error = <i>Globus::GRAM::Error::CONDOR_OS()</i></dt> 
<dd>Create a new CONDOR_OS GRAM error.</dd> 
<dt>$error = <i>Globus::GRAM::Error::RSL_MIN_MEMORY()</i></dt> 
<dd>Create a new RSL_MIN_MEMORY GRAM error.</dd> 
<dt>$error = <i>Globus::GRAM::Error::RSL_MAX_MEMORY()</i></dt> 
<dd>Create a new RSL_MAX_MEMORY GRAM error.</dd> 
<dt>$error = <i>Globus::GRAM::Error::INVALID_MIN_MEMORY()</i></dt> 
<dd>Create a new INVALID_MIN_MEMORY GRAM error.</dd> 
<dt>$error = <i>Globus::GRAM::Error::INVALID_MAX_MEMORY()</i></dt> 
<dd>Create a new INVALID_MAX_MEMORY GRAM error.</dd> 
<dt>$error = <i>Globus::GRAM::Error::HTTP_FRAME_FAILED()</i></dt> 
<dd>Create a new HTTP_FRAME_FAILED GRAM error.</dd> 
<dt>$error = <i>Globus::GRAM::Error::HTTP_UNFRAME_FAILED()</i></dt> 
<dd>Create a new HTTP_UNFRAME_FAILED GRAM error.</dd> 
<dt>$error = <i>Globus::GRAM::Error::HTTP_PACK_FAILED()</i></dt> 
<dd>Create a new HTTP_PACK_FAILED GRAM error.</dd> 
<dt>$error = <i>Globus::GRAM::Error::HTTP_UNPACK_FAILED()</i></dt> 
<dd>Create a new HTTP_UNPACK_FAILED GRAM error.</dd> 
<dt>$error = <i>Globus::GRAM::Error::INVALID_JOB_QUERY()</i></dt> 
<dd>Create a new INVALID_JOB_QUERY GRAM error.</dd> 
<dt>$error = <i>Globus::GRAM::Error::SERVICE_NOT_FOUND()</i></dt> 
<dd>Create a new SERVICE_NOT_FOUND GRAM error.</dd> 
<dt>$error = <i>Globus::GRAM::Error::JOB_QUERY_DENIAL()</i></dt> 
<dd>Create a new JOB_QUERY_DENIAL GRAM error.</dd> 
<dt>$error = <i>Globus::GRAM::Error::CALLBACK_NOT_FOUND()</i></dt> 
<dd>Create a new CALLBACK_NOT_FOUND GRAM error.</dd> 
<dt>$error = <i>Globus::GRAM::Error::BAD_GATEKEEPER_CONTACT()</i></dt> 
<dd>Create a new BAD_GATEKEEPER_CONTACT GRAM error.</dd> 
<dt>$error = <i>Globus::GRAM::Error::POE_NOT_FOUND()</i></dt> 
<dd>Create a new POE_NOT_FOUND GRAM error.</dd> 
<dt>$error = <i>Globus::GRAM::Error::MPIRUN_NOT_FOUND()</i></dt> 
<dd>Create a new MPIRUN_NOT_FOUND GRAM error.</dd> 
<dt>$error = <i>Globus::GRAM::Error::RSL_START_TIME()</i></dt> 
<dd>Create a new RSL_START_TIME GRAM error.</dd> 
<dt>$error = <i>Globus::GRAM::Error::RSL_RESERVATION_HANDLE()</i></dt> 
<dd>Create a new RSL_RESERVATION_HANDLE GRAM error.</dd> 
<dt>$error = <i>Globus::GRAM::Error::RSL_MAX_WALL_TIME()</i></dt> 
<dd>Create a new RSL_MAX_WALL_TIME GRAM error.</dd> 
<dt>$error = <i>Globus::GRAM::Error::INVALID_MAX_WALL_TIME()</i></dt> 
<dd>Create a new INVALID_MAX_WALL_TIME GRAM error.</dd> 
<dt>$error = <i>Globus::GRAM::Error::RSL_MAX_CPU_TIME()</i></dt> 
<dd>Create a new RSL_MAX_CPU_TIME GRAM error.</dd> 
<dt>$error = <i>Globus::GRAM::Error::INVALID_MAX_CPU_TIME()</i></dt> 
<dd>Create a new INVALID_MAX_CPU_TIME GRAM error.</dd> 
<dt>$error = <i>Globus::GRAM::Error::JM_SCRIPT_NOT_FOUND()</i></dt> 
<dd>Create a new JM_SCRIPT_NOT_FOUND GRAM error.</dd> 
<dt>$error = <i>Globus::GRAM::Error::JM_SCRIPT_PERMISSIONS()</i></dt> 
<dd>Create a new JM_SCRIPT_PERMISSIONS GRAM error.</dd> 
<dt>$error = <i>Globus::GRAM::Error::SIGNALING_JOB()</i></dt> 
<dd>Create a new SIGNALING_JOB GRAM error.</dd> 
<dt>$error = <i>Globus::GRAM::Error::UNKNOWN_SIGNAL_TYPE()</i></dt> 
<dd>Create a new UNKNOWN_SIGNAL_TYPE GRAM error.</dd> 
<dt>$error = <i>Globus::GRAM::Error::GETTING_JOBID()</i></dt> 
<dd>Create a new GETTING_JOBID GRAM error.</dd> 
<dt>$error = <i>Globus::GRAM::Error::WAITING_FOR_COMMIT()</i></dt> 
<dd>Create a new WAITING_FOR_COMMIT GRAM error.</dd> 
<dt>$error = <i>Globus::GRAM::Error::COMMIT_TIMED_OUT()</i></dt> 
<dd>Create a new COMMIT_TIMED_OUT GRAM error.</dd> 
<dt>$error = <i>Globus::GRAM::Error::RSL_SAVE_STATE()</i></dt> 
<dd>Create a new RSL_SAVE_STATE GRAM error.</dd> 
<dt>$error = <i>Globus::GRAM::Error::RSL_RESTART()</i></dt> 
<dd>Create a new RSL_RESTART GRAM error.</dd> 
<dt>$error = <i>Globus::GRAM::Error::RSL_TWO_PHASE_COMMIT()</i></dt> 
<dd>Create a new RSL_TWO_PHASE_COMMIT GRAM error.</dd> 
<dt>$error = <i>Globus::GRAM::Error::INVALID_TWO_PHASE_COMMIT()</i></dt> 
<dd>Create a new INVALID_TWO_PHASE_COMMIT GRAM error.</dd> 
<dt>$error = <i>Globus::GRAM::Error::RSL_STDOUT_POSITION()</i></dt> 
<dd>Create a new RSL_STDOUT_POSITION GRAM error.</dd> 
<dt>$error = <i>Globus::GRAM::Error::INVALID_STDOUT_POSITION()</i></dt> 
<dd>Create a new INVALID_STDOUT_POSITION GRAM error.</dd> 
<dt>$error = <i>Globus::GRAM::Error::RSL_STDERR_POSITION()</i></dt> 
<dd>Create a new RSL_STDERR_POSITION GRAM error.</dd> 
<dt>$error = <i>Globus::GRAM::Error::INVALID_STDERR_POSITION()</i></dt> 
<dd>Create a new INVALID_STDERR_POSITION GRAM error.</dd> 
<dt>$error = <i>Globus::GRAM::Error::RESTART_FAILED()</i></dt> 
<dd>Create a new RESTART_FAILED GRAM error.</dd> 
<dt>$error = <i>Globus::GRAM::Error::NO_STATE_FILE()</i></dt> 
<dd>Create a new NO_STATE_FILE GRAM error.</dd> 
<dt>$error = <i>Globus::GRAM::Error::READING_STATE_FILE()</i></dt> 
<dd>Create a new READING_STATE_FILE GRAM error.</dd> 
<dt>$error = <i>Globus::GRAM::Error::WRITING_STATE_FILE()</i></dt> 
<dd>Create a new WRITING_STATE_FILE GRAM error.</dd> 
<dt>$error = <i>Globus::GRAM::Error::OLD_JM_ALIVE()</i></dt> 
<dd>Create a new OLD_JM_ALIVE GRAM error.</dd> 
<dt>$error = <i>Globus::GRAM::Error::TTL_EXPIRED()</i></dt> 
<dd>Create a new TTL_EXPIRED GRAM error.</dd> 
<dt>$error = <i>Globus::GRAM::Error::SUBMIT_UNKNOWN()</i></dt> 
<dd>Create a new SUBMIT_UNKNOWN GRAM error.</dd> 
<dt>$error = <i>Globus::GRAM::Error::RSL_REMOTE_IO_URL()</i></dt> 
<dd>Create a new RSL_REMOTE_IO_URL GRAM error.</dd> 
<dt>$error = <i>Globus::GRAM::Error::WRITING_REMOTE_IO_URL()</i></dt> 
<dd>Create a new WRITING_REMOTE_IO_URL GRAM error.</dd> 
<dt>$error = <i>Globus::GRAM::Error::STDIO_SIZE()</i></dt> 
<dd>Create a new STDIO_SIZE GRAM error.</dd> 
<dt>$error = <i>Globus::GRAM::Error::JM_STOPPED()</i></dt> 
<dd>Create a new JM_STOPPED GRAM error.</dd> 
<dt>$error = <i>Globus::GRAM::Error::USER_PROXY_EXPIRED()</i></dt> 
<dd>Create a new USER_PROXY_EXPIRED GRAM error.</dd> 
<dt>$error = <i>Globus::GRAM::Error::JOB_UNSUBMITTED()</i></dt> 
<dd>Create a new JOB_UNSUBMITTED GRAM error.</dd> 
<dt>$error = <i>Globus::GRAM::Error::INVALID_COMMIT()</i></dt> 
<dd>Create a new INVALID_COMMIT GRAM error.</dd> 
<dt>$error = <i>Globus::GRAM::Error::RSL_SCHEDULER_SPECIFIC()</i></dt> 
<dd>Create a new RSL_SCHEDULER_SPECIFIC GRAM error.</dd> 
<dt>$error = <i>Globus::GRAM::Error::STAGE_IN_FAILED()</i></dt> 
<dd>Create a new STAGE_IN_FAILED GRAM error.</dd> 
<dt>$error = <i>Globus::GRAM::Error::INVALID_SCRATCH()</i></dt> 
<dd>Create a new INVALID_SCRATCH GRAM error.</dd> 
<dt>$error = <i>Globus::GRAM::Error::RSL_CACHE()</i></dt> 
<dd>Create a new RSL_CACHE GRAM error.</dd> 
<dt>$error = <i>Globus::GRAM::Error::INVALID_SUBMIT_ATTRIBUTE()</i></dt> 
<dd>Create a new INVALID_SUBMIT_ATTRIBUTE GRAM error.</dd> 
<dt>$error = <i>Globus::GRAM::Error::INVALID_STDIO_UPDATE_ATTRIBUTE()</i></dt> 
<dd>Create a new INVALID_STDIO_UPDATE_ATTRIBUTE GRAM error.</dd> 
<dt>$error = <i>Globus::GRAM::Error::INVALID_RESTART_ATTRIBUTE()</i></dt> 
<dd>Create a new INVALID_RESTART_ATTRIBUTE GRAM error.</dd> 
<dt>$error = <i>Globus::GRAM::Error::RSL_FILE_STAGE_IN()</i></dt> 
<dd>Create a new RSL_FILE_STAGE_IN GRAM error.</dd> 
<dt>$error = <i>Globus::GRAM::Error::RSL_FILE_STAGE_IN_SHARED()</i></dt> 
<dd>Create a new RSL_FILE_STAGE_IN_SHARED GRAM error.</dd> 
<dt>$error = <i>Globus::GRAM::Error::RSL_FILE_STAGE_OUT()</i></dt> 
<dd>Create a new RSL_FILE_STAGE_OUT GRAM error.</dd> 
<dt>$error = <i>Globus::GRAM::Error::RSL_GASS_CACHE()</i></dt> 
<dd>Create a new RSL_GASS_CACHE GRAM error.</dd> 
<dt>$error = <i>Globus::GRAM::Error::RSL_FILE_CLEANUP()</i></dt> 
<dd>Create a new RSL_FILE_CLEANUP GRAM error.</dd> 
<dt>$error = <i>Globus::GRAM::Error::RSL_SCRATCH()</i></dt> 
<dd>Create a new RSL_SCRATCH GRAM error.</dd> 
<dt>$error = <i>Globus::GRAM::Error::INVALID_SCHEDULER_SPECIFIC()</i></dt> 
<dd>Create a new INVALID_SCHEDULER_SPECIFIC GRAM error.</dd> 
<dt>$error = <i>Globus::GRAM::Error::UNDEFINED_ATTRIBUTE()</i></dt> 
<dd>Create a new UNDEFINED_ATTRIBUTE GRAM error.</dd> 
<dt>$error = <i>Globus::GRAM::Error::INVALID_CACHE()</i></dt> 
<dd>Create a new INVALID_CACHE GRAM error.</dd> 
<dt>$error = <i>Globus::GRAM::Error::INVALID_SAVE_STATE()</i></dt> 
<dd>Create a new INVALID_SAVE_STATE GRAM error.</dd> 
<dt>$error = <i>Globus::GRAM::Error::OPENING_VALIDATION_FILE()</i></dt> 
<dd>Create a new OPENING_VALIDATION_FILE GRAM error.</dd> 
<dt>$error = <i>Globus::GRAM::Error::READING_VALIDATION_FILE()</i></dt> 
<dd>Create a new READING_VALIDATION_FILE GRAM error.</dd> 
<dt>$error = <i>Globus::GRAM::Error::RSL_PROXY_TIMEOUT()</i></dt> 
<dd>Create a new RSL_PROXY_TIMEOUT GRAM error.</dd> 
<dt>$error = <i>Globus::GRAM::Error::INVALID_PROXY_TIMEOUT()</i></dt> 
<dd>Create a new INVALID_PROXY_TIMEOUT GRAM error.</dd> 
<dt>$error = <i>Globus::GRAM::Error::STAGE_OUT_FAILED()</i></dt> 
<dd>Create a new STAGE_OUT_FAILED GRAM error.</dd> 
<dt>$error = <i>Globus::GRAM::Error::JOB_CONTACT_NOT_FOUND()</i></dt> 
<dd>Create a new JOB_CONTACT_NOT_FOUND GRAM error.</dd> 
<dt>$error = <i>Globus::GRAM::Error::DELEGATION_FAILED()</i></dt> 
<dd>Create a new DELEGATION_FAILED GRAM error.</dd> 
<dt>$error = <i>Globus::GRAM::Error::LOCKING_STATE_LOCK_FILE()</i></dt> 
<dd>Create a new LOCKING_STATE_LOCK_FILE GRAM error.</dd> 
<dt>$error = <i>Globus::GRAM::Error::INVALID_ATTR()</i></dt> 
<dd>Create a new INVALID_ATTR GRAM error.</dd> 
<dt>$error = <i>Globus::GRAM::Error::NULL_PARAMETER()</i></dt> 
<dd>Create a new NULL_PARAMETER GRAM error.</dd> 
<dt>$error = <i>Globus::GRAM::Error::STILL_STREAMING()</i></dt> 
<dd>Create a new STILL_STREAMING GRAM error.</dd> 
<dt>$error = <i>Globus::GRAM::Error::AUTHORIZATION_DENIED()</i></dt> 
<dd>Create a new AUTHORIZATION_DENIED GRAM error.</dd> 
<dt>$error = <i>Globus::GRAM::Error::AUTHORIZATION_SYSTEM_FAILURE()</i></dt> 
<dd>Create a new AUTHORIZATION_SYSTEM_FAILURE GRAM error.</dd> 
<dt>$error = <i>Globus::GRAM::Error::AUTHORIZATION_DENIED_JOB_ID()</i></dt> 
<dd>Create a new AUTHORIZATION_DENIED_JOB_ID GRAM error.</dd> 
<dt>$error = <i>Globus::GRAM::Error::AUTHORIZATION_DENIED_EXECUTABLE()</i></dt> 
<dd>Create a new AUTHORIZATION_DENIED_EXECUTABLE GRAM error.</dd> 
<dt>$error = <i>Globus::GRAM::Error::RSL_USER_NAME()</i></dt> 
<dd>Create a new RSL_USER_NAME GRAM error.</dd> 
<dt>$error = <i>Globus::GRAM::Error::INVALID_USER_NAME()</i></dt> 
<dd>Create a new INVALID_USER_NAME GRAM error.</dd> 
<dt>$error = <i>Globus::GRAM::Error::LAST()</i></dt> 
<dd>Create a new LAST GRAM error.</dd>
</dl>
