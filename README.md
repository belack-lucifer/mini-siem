# Mini SIEM

A lightweight Security Information and Event Management system built with Python and FastAPI.

Mini SIEM is a defensive security project designed to collect security events, evaluate detection rules, and generate alerts for suspicious activity.

## Features

- Security event ingestion
- Detection rule engine
- Alert generation
- Severity classification
- REST API
- Interactive API documentation
- Docker support
- Automated testing

## Detection Rules

The current version includes:

- `AUTH-001` - Repeated failed login detection
- `AUTH-002` - Account disabled event detection

## Architecture

```text
Security Event
      |
      v
Event Ingestion
      |
      v
Detection Engine
      |
      v
Alert Generation
      |
      v
REST API