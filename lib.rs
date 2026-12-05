/// Deterministic, bounded risk score for defensive alert prioritisation.
/// Inputs are counts from an already-authorised telemetry pipeline.
pub fn score(auth_failures: u32, distinct_event_types: u32, max_severity: u32) -> u8 {
    let auth_component = auth_failures.min(5) * 12;
    let diversity_component = distinct_event_types.min(4) * 7;
    let severity_component = max_severity.min(5) * 3;
    (auth_component + diversity_component + severity_component).min(100) as u8
}

#[cfg(test)]
mod tests {
    use super::*;
    #[test]
    fn score_is_bounded() {
        assert_eq!(score(100, 100, 100), 100);
    }
    #[test]
    fn empty_input_has_zero_score() {
        assert_eq!(score(0, 0, 0), 0);
    }
}
